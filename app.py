import os
import secrets
from functools import wraps
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

from flask import (
    Flask,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    send_file,
    session,
    url_for,
)
from sqlalchemy import func, or_
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename

from config import BASE_DIR, Config
from translations import get_lang, role_label, t, translations
from migrate_db import migrate_db
from seed_data import seed_physics_course
from models import Achievement, Certificate, Course, Lesson, Notification, Progress, Question, Quiz, QuizResult, User, db, utcnow
from services import (
    build_course_materials_text,
    create_certificate_pdf,
    delete_course,
    extract_youtube_id,
    generate_quiz_with_openai,
)

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)


def flash_t(key, category="info", **fmt):
    flash(t(key, **fmt), category)


def notify_t(user_id, key, **fmt):
    db.session.add(Notification(user_id=user_id, message=t(key, **fmt)))
    db.session.commit()


@app.before_request
def load_language():
    if "lang" not in session:
        cookie_lang = request.cookies.get("lang")
        session["lang"] = cookie_lang if cookie_lang in translations else "kk"


@app.route("/set-language/<lang>")
def set_language(lang):
    if lang in translations:
        session["lang"] = lang
    next_url = request.referrer or url_for("index")
    resp = redirect(next_url)
    if lang in translations:
        resp.set_cookie("lang", lang, max_age=365 * 24 * 3600)
    return resp


@app.template_filter("cover_url")
def cover_url(path):
    if not path:
        return ""
    if path.startswith("http://") or path.startswith("https://"):
        return path
    return url_for("static", filename=path)


def get_verify_base_url():
    base = (app.config.get("CERTIFICATE_VERIFY_BASE") or "").strip().rstrip("/")
    if base:
        return base
    from network import get_lan_ip

    return f"http://{get_lan_ip()}:{app.config['PORT']}"

UPLOAD_DIRS = {
    "courses": Config.UPLOAD_FOLDER / "courses",
    "lessons": Config.UPLOAD_FOLDER / "lessons",
    "certificates": Config.UPLOAD_FOLDER / "certificates",
}


def allowed_file(filename, allowed):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed


def save_upload(file, subfolder, prefix=""):
    if not file or not file.filename:
        return None
    filename = secure_filename(file.filename)
    ext = filename.rsplit(".", 1)[-1].lower()
    unique_name = f"{prefix}{secrets.token_hex(8)}.{ext}"
    folder = UPLOAD_DIRS[subfolder]
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / unique_name
    file.save(path)
    return f"uploads/{subfolder}/{unique_name}"


def login_required(role=None):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            user_id = session.get("user_id")
            if not user_id:
                flash_t("flash_login_required", "warning")
                return redirect(url_for("login"))
            user = User.query.get(user_id)
            if not user or user.is_blocked:
                session.clear()
                flash_t("flash_access_denied", "danger")
                return redirect(url_for("login"))
            if user.role == "teacher":
                if user.status == "rejected":
                    session.clear()
                    flash_t("flash_teacher_rejected", "danger")
                    return redirect(url_for("login"))
                if not user.is_approved or user.status != "active":
                    session.clear()
                    flash_t("flash_teacher_pending", "warning")
                    return redirect(url_for("login"))
            if role and user.role not in (role if isinstance(role, (list, tuple)) else [role]):
                flash_t("flash_no_permission", "danger")
                return redirect(url_for("dashboard"))
            user.last_activity = utcnow()
            db.session.commit()
            return view(*args, **kwargs)

        return wrapped

    return decorator


def current_user():
    uid = session.get("user_id")
    return User.query.get(uid) if uid else None


def notify(user_id, message):
    db.session.add(Notification(user_id=user_id, message=message))
    db.session.commit()


def course_progress_stats(student_id, course):
    lessons = course.lessons
    total = len(lessons)
    if not total:
        return 0, 0, 0, False
    completed = Progress.query.filter_by(student_id=student_id, course_id=course.id, completed=True).count()
    pct = int((completed / total) * 100)
    return completed, total, pct, completed >= total


def course_progress_percent(student_id, course):
    _, _, pct, _ = course_progress_stats(student_id, course)
    return pct


def mark_lesson_complete(student, lesson, course):
    prog = Progress.query.filter_by(student_id=student.id, lesson_id=lesson.id).first()
    if prog and prog.completed:
        return prog
    if not prog:
        prog = Progress(
            student_id=student.id,
            course_id=course.id,
            lesson_id=lesson.id,
            completed=True,
            completed_at=utcnow(),
        )
        db.session.add(prog)
    else:
        prog.completed = True
        prog.completed_at = utcnow()
    db.session.commit()

    completed, total, pct, is_complete = course_progress_stats(student.id, course)
    if is_complete:
        existing = Achievement.query.filter_by(
            user_id=student.id, title="Курс завершён", description=f"«{course.title}»"
        ).first()
        if not existing:
            db.session.add(
                Achievement(
                    user_id=student.id,
                    title="Курс завершён",
                    description=f"«{course.title}»",
                    icon="certificate",
                )
            )
            notify(student.id, t("notify_course_done", title=course.title, pct=pct))
            db.session.commit()
        check_and_issue_certificate(student, course)
    return prog


def certificate_requirements(student, course):
    """Возвращает (eligible, missing_lessons, missing_quizzes)."""
    missing_lessons = []
    for lesson in course.lessons:
        prog = Progress.query.filter_by(student_id=student.id, lesson_id=lesson.id, completed=True).first()
        if not prog:
            missing_lessons.append(lesson)

    missing_quizzes = []
    for quiz in course.quizzes:
        passed = QuizResult.query.filter_by(student_id=student.id, quiz_id=quiz.id, passed=True).first()
        if not passed:
            missing_quizzes.append(quiz)

    eligible = not missing_lessons and not missing_quizzes
    return eligible, missing_lessons, missing_quizzes


def check_and_issue_certificate(student, course):
    existing = Certificate.query.filter_by(student_id=student.id, course_id=course.id).first()
    if existing:
        return existing

    lessons = course.lessons
    if lessons:
        for lesson in lessons:
            prog = Progress.query.filter_by(student_id=student.id, lesson_id=lesson.id, completed=True).first()
            if not prog:
                return None

    quizzes = course.quizzes
    avg_percent = 100.0
    if quizzes:
        for quiz in quizzes:
            best = (
                QuizResult.query.filter_by(student_id=student.id, quiz_id=quiz.id, passed=True)
                .order_by(QuizResult.percentage.desc())
                .first()
            )
            if not best:
                return None
        results = (
            db.session.query(func.avg(QuizResult.percentage))
            .filter(QuizResult.student_id == student.id, QuizResult.quiz_id.in_([q.id for q in quizzes]), QuizResult.passed == True)
            .scalar()
        )
        avg_percent = float(results or 100)

    cert = Certificate(student_id=student.id, course_id=course.id, certificate_code="PENDING", score_percent=avg_percent)
    db.session.add(cert)
    db.session.flush()
    cert.certificate_code = f"PS-{cert.id:06d}"
    db.session.add(
        Achievement(
            user_id=student.id,
            title="Сертификат получен",
            description=f"Завершён курс «{course.title}»",
            icon="certificate",
        )
    )
    notify(student.id, t("notify_cert", title=course.title))
    db.session.commit()

    teacher = User.query.get(course.teacher_id)
    verify_url = f"{get_verify_base_url()}/verify/{cert.certificate_code}"
    pdf_path = UPLOAD_DIRS["certificates"] / f"{cert.certificate_code}.pdf"
    create_certificate_pdf(cert, student, course, teacher, verify_url, pdf_path)
    return cert


@app.context_processor
def inject_globals():
    user = current_user()
    notifications = []
    unread = 0
    if user:
        notifications = Notification.query.filter_by(user_id=user.id).order_by(Notification.created_at.desc()).limit(8).all()
        unread = Notification.query.filter_by(user_id=user.id, is_read=False).count()
    return dict(current_user=user, notifications=notifications, unread_notifications=unread, t=t, lang=get_lang(), role_label=role_label)


@app.route("/")
def index():
    if session.get("user_id"):
        return redirect(url_for("dashboard"))
    courses = Course.query.order_by(Course.created_at.desc()).limit(6).all()
    return render_template("index.html", courses=courses)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = User.query.filter_by(email=email).first()
        if not user or not check_password_hash(user.password, password):
            flash_t("flash_bad_credentials", "danger")
        elif user.is_blocked:
            flash_t("flash_account_blocked", "danger")
        elif user.role == "teacher" and user.status == "rejected":
            flash_t("flash_teacher_rejected", "danger")
        elif user.role == "teacher" and not user.is_approved:
            flash_t("flash_teacher_pending", "warning")
        else:
            session["user_id"] = user.id
            session["role"] = user.role
            user.last_activity = utcnow()
            db.session.commit()
            flash_t("flash_welcome", "success", name=user.full_name)
            return redirect(url_for("dashboard"))
    return render_template("auth/login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash_t("flash_logged_out", "info")
    return redirect(url_for("index"))


@app.route("/register/student", methods=["GET", "POST"])
def register_student():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        group_name = request.form.get("group_name", "").strip()
        if User.query.filter_by(email=email).first():
            flash_t("flash_email_exists", "danger")
        elif len(password) < 6:
            flash_t("flash_password_short", "danger")
        else:
            user = User(
                full_name=full_name,
                email=email,
                password=generate_password_hash(password),
                role="student",
                group_name=group_name,
                is_approved=True,
                status="active",
            )
            db.session.add(user)
            db.session.commit()
            notify(user.id, t("notify_welcome"))
            flash_t("flash_register_ok", "success")
            return redirect(url_for("login"))
    return render_template("auth/register_student.html")


@app.route("/register/teacher", methods=["GET", "POST"])
def register_teacher():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if User.query.filter_by(email=email).first():
            flash_t("flash_email_exists", "danger")
        elif len(password) < 6:
            flash_t("flash_password_short", "danger")
        else:
            user = User(
                full_name=full_name,
                email=email,
                password=generate_password_hash(password),
                role="teacher",
                is_approved=False,
                status="pending",
            )
            db.session.add(user)
            db.session.commit()
            notify(user.id, t("flash_teacher_sent"))
            flash_t("flash_teacher_sent", "success")
            return redirect(url_for("login"))
    return render_template("auth/register_teacher.html")


@app.route("/dashboard")
@login_required()
def dashboard():
    user = current_user()
    if user.role == "admin":
        return redirect(url_for("admin_dashboard"))
    if user.role == "teacher":
        return redirect(url_for("teacher_dashboard"))
    return redirect(url_for("student_dashboard"))


# ===================== ADMIN =====================

@app.route("/admin/dashboard")
@login_required("admin")
def admin_dashboard():
    stats = {
        "users": User.query.count(),
        "students": User.query.filter_by(role="student").count(),
        "teachers": User.query.filter_by(role="teacher").count(),
        "pending_teachers": User.query.filter_by(role="teacher", status="pending").count(),
        "courses": Course.query.count(),
        "quizzes": Quiz.query.count(),
        "certificates": Certificate.query.count(),
        "completed": Certificate.query.count(),
    }
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    return render_template("admin/dashboard.html", stats=stats, recent_users=recent_users)


@app.route("/admin/users")
@login_required("admin")
def admin_users():
    role_filter = request.args.get("role", "")
    q = User.query
    if role_filter:
        q = q.filter_by(role=role_filter)
    users = q.order_by(User.created_at.desc()).all()
    return render_template("admin/users.html", users=users, role_filter=role_filter)


@app.route("/admin/users/<int:user_id>/block", methods=["POST"])
@login_required("admin")
def admin_block_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.role == "admin":
        flash_t("flash_cannot_block_admin", "danger")
    else:
        user.is_blocked = not user.is_blocked
        db.session.commit()
        flash_t("flash_user_status", "success")
    return redirect(url_for("admin_users"))


@app.route("/admin/users/<int:user_id>/delete", methods=["POST"])
@login_required("admin")
def admin_delete_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.role == "admin":
        flash_t("flash_cannot_delete_admin", "danger")
    else:
        db.session.delete(user)
        db.session.commit()
        flash_t("flash_user_deleted", "success")
    return redirect(url_for("admin_users"))


@app.route("/admin/users/<int:user_id>/edit", methods=["POST"])
@login_required("admin")
def admin_edit_user(user_id):
    user = User.query.get_or_404(user_id)
    user.email = request.form.get("email", user.email).strip().lower()
    user.full_name = request.form.get("full_name", user.full_name).strip()
    new_password = request.form.get("password", "")
    if new_password:
        user.password = generate_password_hash(new_password)
    db.session.commit()
    flash_t("flash_user_updated", "success")
    return redirect(url_for("admin_users"))


@app.route("/admin/courses")
@login_required("admin")
def admin_courses():
    courses = Course.query.order_by(Course.created_at.desc()).all()
    return render_template("admin/courses.html", courses=courses)


@app.route("/admin/courses/<int:course_id>/delete", methods=["POST"])
@login_required("admin")
def admin_delete_course(course_id):
    course = Course.query.get_or_404(course_id)
    title = course.title
    try:
        delete_course(course)
        db.session.commit()
        flash_t("flash_course_deleted", "success", title=title)
    except Exception:
        db.session.rollback()
        flash_t("flash_course_delete_fail", "danger")
    return redirect(url_for("admin_courses"))


@app.route("/admin/statistics")
@login_required("admin")
def admin_statistics():
    stats = {
        "users": User.query.count(),
        "students": User.query.filter_by(role="student").count(),
        "teachers": User.query.filter_by(role="teacher").count(),
        "courses": Course.query.count(),
        "quizzes": Quiz.query.count(),
        "certificates": Certificate.query.count(),
        "completed": Certificate.query.count(),
        "results": QuizResult.query.count(),
    }
    top_students = (
        db.session.query(User, func.count(Certificate.id).label("cert_count"))
        .join(Certificate, Certificate.student_id == User.id)
        .filter(User.role == "student")
        .group_by(User.id)
        .order_by(func.count(Certificate.id).desc())
        .limit(10)
        .all()
    )
    return render_template("admin/statistics.html", stats=stats, top_students=top_students)


@app.route("/admin/teacher-requests")
@login_required("admin")
def admin_teacher_requests():
    teachers = (
        User.query.filter_by(role="teacher")
        .filter(User.status.in_(["pending", "rejected", "active"]))
        .order_by(User.created_at.desc())
        .all()
    )
    pending_count = User.query.filter_by(role="teacher", status="pending").count()
    return render_template("admin/teacher_requests.html", teachers=teachers, pending_count=pending_count)


@app.route("/admin/teacher/approve/<int:user_id>", methods=["POST"])
@login_required("admin")
def admin_teacher_approve(user_id):
    user = User.query.get_or_404(user_id)
    if user.role != "teacher":
        flash_t("flash_not_teacher", "danger")
    else:
        user.is_approved = True
        user.status = "active"
        db.session.commit()
        notify(user.id, t("notify_teacher_ok"))
        flash_t("flash_teacher_approved", "success", name=user.full_name)
    return redirect(url_for("admin_teacher_requests"))


@app.route("/admin/teacher/reject/<int:user_id>", methods=["POST"])
@login_required("admin")
def admin_teacher_reject(user_id):
    user = User.query.get_or_404(user_id)
    if user.role != "teacher":
        flash_t("flash_not_teacher", "danger")
    else:
        user.is_approved = False
        user.status = "rejected"
        db.session.commit()
        notify(user.id, t("notify_teacher_no"))
        flash_t("flash_request_rejected", "info", name=user.full_name)
    return redirect(url_for("admin_teacher_requests"))


# ===================== TEACHER =====================

@app.route("/teacher/dashboard")
@login_required("teacher")
def teacher_dashboard():
    user = current_user()
    courses = Course.query.filter_by(teacher_id=user.id).all()
    course_ids = [c.id for c in courses]
    students_count = (
        db.session.query(func.count(func.distinct(Progress.student_id)))
        .filter(Progress.course_id.in_(course_ids))
        .scalar()
        if course_ids
        else 0
    )
    certs = Certificate.query.filter(Certificate.course_id.in_(course_ids)).count() if course_ids else 0
    return render_template(
        "teacher/dashboard.html",
        courses=courses,
        students_count=students_count,
        certs_count=certs,
    )


@app.route("/teacher/courses")
@login_required("teacher")
def teacher_courses():
    user = current_user()
    courses = Course.query.filter_by(teacher_id=user.id).order_by(Course.created_at.desc()).all()
    return render_template("teacher/courses.html", courses=courses)


@app.route("/teacher/courses/create", methods=["GET", "POST"])
@login_required("teacher")
def teacher_create_course():
    user = current_user()
    if request.method == "POST":
        cover = save_upload(request.files.get("cover_image"), "courses", "cover_")
        course = Course(
            title=request.form.get("title", "").strip(),
            description=request.form.get("description", "").strip(),
            cover_image=cover,
            teacher_id=user.id,
            category=request.form.get("category", "Общее").strip(),
        )
        db.session.add(course)
        db.session.commit()
        flash_t("flash_course_created", "success")
        return redirect(url_for("teacher_edit_course", course_id=course.id))
    categories = db.session.query(Course.category).distinct().all()
    return render_template("teacher/create_course.html", categories=[c[0] for c in categories])


@app.route("/teacher/courses/<int:course_id>/edit", methods=["GET", "POST"])
@login_required("teacher")
def teacher_edit_course(course_id):
    user = current_user()
    course = Course.query.get_or_404(course_id)
    if course.teacher_id != user.id:
        flash_t("flash_no_access", "danger")
        return redirect(url_for("teacher_courses"))
    if request.method == "POST":
        course.title = request.form.get("title", course.title).strip()
        course.description = request.form.get("description", course.description or "").strip()
        course.category = request.form.get("category", course.category).strip()
        cover = save_upload(request.files.get("cover_image"), "courses", "cover_")
        if cover:
            course.cover_image = cover
        db.session.commit()
        flash_t("flash_course_updated", "success")
        return redirect(url_for("teacher_edit_course", course_id=course.id))
    return render_template("teacher/edit_course.html", course=course)


@app.route("/teacher/courses/<int:course_id>/delete", methods=["POST"])
@login_required("teacher")
def teacher_delete_course(course_id):
    user = current_user()
    course = Course.query.get_or_404(course_id)
    if course.teacher_id != user.id:
        flash_t("flash_no_access", "danger")
        return redirect(url_for("teacher_courses"))
    title = course.title
    try:
        delete_course(course)
        db.session.commit()
        flash_t("flash_course_deleted", "success", title=title)
    except Exception:
        db.session.rollback()
        flash_t("flash_course_delete_fail", "danger")
    return redirect(url_for("teacher_courses"))


@app.route("/teacher/courses/<int:course_id>/lessons", methods=["GET", "POST"])
@login_required("teacher")
def teacher_lessons(course_id):
    user = current_user()
    course = Course.query.get_or_404(course_id)
    if course.teacher_id != user.id:
        flash_t("flash_no_access", "danger")
        return redirect(url_for("teacher_courses"))

    if request.method == "POST":
        order = len(course.lessons) + 1
        lesson = Lesson(
            course_id=course.id,
            title=request.form.get("title", "").strip(),
            description=request.form.get("description", "").strip(),
            content=request.form.get("content", "").strip(),
            youtube_url=request.form.get("youtube_url", "").strip(),
            video_description=request.form.get("video_description", "").strip(),
            lesson_order=order,
        )
        lesson.pdf_file = save_upload(request.files.get("pdf_file"), "lessons", "pdf_")
        lesson.video_file = save_upload(request.files.get("video_file"), "lessons", "video_")
        db.session.add(lesson)
        db.session.commit()
        flash_t("flash_lesson_added", "success")
        return redirect(url_for("teacher_lessons", course_id=course.id))

    lessons = Lesson.query.filter_by(course_id=course.id).order_by(Lesson.lesson_order).all()
    quizzes = Quiz.query.filter_by(course_id=course.id).all()
    return render_template("teacher/lessons.html", course=course, lessons=lessons, quizzes=quizzes)


@app.route("/teacher/lessons/<int:lesson_id>/delete", methods=["POST"])
@login_required("teacher")
def teacher_delete_lesson(lesson_id):
    user = current_user()
    lesson = Lesson.query.get_or_404(lesson_id)
    course = Course.query.get(lesson.course_id)
    if course.teacher_id != user.id:
        flash_t("flash_no_access", "danger")
    else:
        db.session.delete(lesson)
        db.session.commit()
        flash_t("flash_lesson_deleted", "success")
    return redirect(url_for("teacher_lessons", course_id=lesson.course_id))


@app.route("/teacher/courses/<int:course_id>/quiz/create", methods=["POST"])
@login_required("teacher")
def teacher_create_quiz(course_id):
    user = current_user()
    course = Course.query.get_or_404(course_id)
    if course.teacher_id != user.id:
        flash_t("flash_no_access", "danger")
        return redirect(url_for("teacher_courses"))
    quiz = Quiz(
        course_id=course.id,
        title=request.form.get("title", "Тест").strip(),
        passing_score=int(request.form.get("passing_score", 70)),
    )
    db.session.add(quiz)
    db.session.commit()
    flash_t("flash_quiz_created", "success")
    return redirect(url_for("teacher_quiz_edit", quiz_id=quiz.id))


@app.route("/teacher/quiz/<int:quiz_id>/edit", methods=["GET", "POST"])
@login_required("teacher")
def teacher_quiz_edit(quiz_id):
    user = current_user()
    quiz = Quiz.query.get_or_404(quiz_id)
    course = Course.query.get(quiz.course_id)
    if course.teacher_id != user.id:
        flash_t("flash_no_access", "danger")
        return redirect(url_for("teacher_courses"))

    if request.method == "POST":
        action = request.form.get("action")
        if action == "update_quiz":
            quiz.title = request.form.get("title", quiz.title).strip()
            quiz.passing_score = int(request.form.get("passing_score", quiz.passing_score))
            db.session.commit()
            flash_t("flash_quiz_saved", "success")
        elif action == "add_question":
            q = Question(
                quiz_id=quiz.id,
                question_text=request.form.get("question_text", "").strip(),
                option_a=request.form.get("option_a", "").strip(),
                option_b=request.form.get("option_b", "").strip(),
                option_c=request.form.get("option_c", "").strip(),
                option_d=request.form.get("option_d", "").strip(),
                correct_answer=request.form.get("correct_answer", "A").upper(),
            )
            db.session.add(q)
            quiz.question_count = len(quiz.questions) + 1
            db.session.commit()
            flash_t("flash_question_added", "success")
        elif action == "delete_question":
            qid = int(request.form.get("question_id"))
            q = Question.query.get_or_404(qid)
            if q.quiz_id == quiz.id:
                db.session.delete(q)
                quiz.question_count = Question.query.filter_by(quiz_id=quiz.id).count() - 1
                db.session.commit()
                flash_t("flash_question_deleted", "success")
        elif action == "update_question":
            q = Question.query.get_or_404(int(request.form.get("question_id")))
            if q.quiz_id == quiz.id:
                q.question_text = request.form.get("question_text", "").strip()
                q.option_a = request.form.get("option_a", "").strip()
                q.option_b = request.form.get("option_b", "").strip()
                q.option_c = request.form.get("option_c", "").strip()
                q.option_d = request.form.get("option_d", "").strip()
                q.correct_answer = request.form.get("correct_answer", "A").upper()
                db.session.commit()
                flash_t("flash_question_updated", "success")
        return redirect(url_for("teacher_quiz_edit", quiz_id=quiz.id))

    questions = Question.query.filter_by(quiz_id=quiz.id).all()
    quiz.question_count = len(questions)
    db.session.commit()
    return render_template("teacher/quiz_edit.html", quiz=quiz, course=course, questions=questions)


@app.route("/teacher/quiz/<int:quiz_id>/delete", methods=["POST"])
@login_required("teacher")
def teacher_delete_quiz(quiz_id):
    user = current_user()
    quiz = Quiz.query.get_or_404(quiz_id)
    course = Course.query.get(quiz.course_id)
    cid = course.id
    if course.teacher_id != user.id:
        flash_t("flash_no_access", "danger")
    else:
        db.session.delete(quiz)
        db.session.commit()
        flash_t("flash_quiz_deleted", "success")
    return redirect(url_for("teacher_lessons", course_id=cid))


@app.route("/teacher/quiz-generator", methods=["GET", "POST"])
@login_required("teacher")
def teacher_quiz_generator():
    user = current_user()
    courses = Course.query.filter_by(teacher_id=user.id).all()
    generated = session.pop("ai_generated_questions", None)
    course_id = session.pop("ai_course_id", None)

    if request.method == "POST":
        action = request.form.get("action", "generate")
        course_id = int(request.form.get("course_id", 0))
        course = Course.query.get_or_404(course_id)
        if course.teacher_id != user.id:
            flash_t("flash_no_access", "danger")
            return redirect(url_for("teacher_quiz_generator"))

        if action == "generate":
            num = min(max(int(request.form.get("num_questions", 5)), 1), 20)
            materials = build_course_materials_text(course.lessons)
            if not materials.strip():
                flash_t("flash_add_materials", "warning")
                return redirect(url_for("teacher_quiz_generator"))
            questions, error = generate_quiz_with_openai(
                materials,
                num,
                app.config.get("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY", ""),
                app.config.get("OPENAI_MODEL") or os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            )
            if error:
                flash(error, "danger")
            else:
                session["ai_generated_questions"] = questions
                session["ai_course_id"] = course_id
                session["ai_quiz_title"] = request.form.get("quiz_title", f"AI Тест — {course.title}")
                session["ai_passing_score"] = int(request.form.get("passing_score", 70))
                flash_t("flash_ai_generated", "success", count=len(questions))
            return redirect(url_for("teacher_quiz_generator"))

        if action == "save":
            questions = []
            indices = request.form.getlist("q_index")
            for idx in indices:
                questions.append(
                    {
                        "question": request.form.get(f"question_{idx}", ""),
                        "option_a": request.form.get(f"option_a_{idx}", ""),
                        "option_b": request.form.get(f"option_b_{idx}", ""),
                        "option_c": request.form.get(f"option_c_{idx}", ""),
                        "option_d": request.form.get(f"option_d_{idx}", ""),
                        "correct_answer": request.form.get(f"correct_{idx}", "A").upper(),
                    }
                )
            if not questions:
                flash_t("flash_no_questions", "danger")
                return redirect(url_for("teacher_quiz_generator"))
            quiz = Quiz(
                course_id=course_id,
                title=request.form.get("quiz_title", "AI Тест").strip(),
                passing_score=int(request.form.get("passing_score", 70)),
                question_count=len(questions),
            )
            db.session.add(quiz)
            db.session.flush()
            for item in questions:
                db.session.add(
                    Question(
                        quiz_id=quiz.id,
                        question_text=item["question"],
                        option_a=item["option_a"],
                        option_b=item["option_b"],
                        option_c=item["option_c"],
                        option_d=item["option_d"],
                        correct_answer=item["correct_answer"],
                    )
                )
            db.session.commit()
            flash_t("flash_quiz_saved_system", "success")
            return redirect(url_for("teacher_quiz_edit", quiz_id=quiz.id))

    if not generated and session.get("ai_generated_questions"):
        generated = session.get("ai_generated_questions")
        course_id = session.get("ai_course_id")

    return render_template(
        "teacher/quiz_generator.html",
        courses=courses,
        generated=generated or session.get("ai_generated_questions"),
        ai_course_id=course_id or session.get("ai_course_id"),
        ai_quiz_title=session.get("ai_quiz_title", ""),
        ai_passing_score=session.get("ai_passing_score", 70),
    )


@app.route("/teacher/students-results")
@login_required("teacher")
def teacher_students_results():
    user = current_user()
    courses = Course.query.filter_by(teacher_id=user.id).all()
    course_id = request.args.get("course_id", type=int)
    results = []
    stats = {}
    selected = None
    if course_id:
        selected = Course.query.get(course_id)
        if selected and selected.teacher_id == user.id:
            quiz_ids = [q.id for q in selected.quizzes]
            if quiz_ids:
                results = (
                    QuizResult.query.filter(QuizResult.quiz_id.in_(quiz_ids))
                    .order_by(QuizResult.created_at.desc())
                    .all()
                )
            certs = Certificate.query.filter_by(course_id=course_id).count()
            stats = {"certificates": certs, "results": len(results)}
    return render_template(
        "teacher/students_results.html",
        courses=courses,
        results=results,
        selected_course=selected,
        stats=stats,
    )


# ===================== STUDENT =====================

@app.route("/student/dashboard")
@login_required("student")
def student_dashboard():
    user = current_user()
    certs = Certificate.query.filter_by(student_id=user.id).count()
    results = QuizResult.query.filter_by(student_id=user.id).order_by(QuizResult.created_at.desc()).limit(5).all()
    achievements = Achievement.query.filter_by(user_id=user.id).order_by(Achievement.earned_at.desc()).limit(5).all()
    in_progress = []
    for course in Course.query.limit(20).all():
        pct = course_progress_percent(user.id, course)
        if 0 < pct < 100:
            in_progress.append((course, pct))
    return render_template(
        "student/dashboard.html",
        certs_count=certs,
        recent_results=results,
        achievements=achievements,
        in_progress=in_progress[:4],
    )


@app.route("/student/courses")
@login_required("student")
def student_courses():
    q = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    query = Course.query
    if q:
        query = query.filter(or_(Course.title.ilike(f"%{q}%"), Course.description.ilike(f"%{q}%")))
    if category:
        query = query.filter_by(category=category)
    courses = query.order_by(Course.created_at.desc()).all()
    categories = [c[0] for c in db.session.query(Course.category).distinct().all()]
    user = current_user()
    progress_map = {c.id: course_progress_percent(user.id, c) for c in courses}
    return render_template(
        "student/courses.html",
        courses=courses,
        categories=categories,
        progress_map=progress_map,
        q=q,
        category=category,
    )


@app.route("/student/course/<int:course_id>")
@login_required("student")
def student_course_view(course_id):
    user = current_user()
    course = Course.query.get_or_404(course_id)
    lessons = Lesson.query.filter_by(course_id=course.id).order_by(Lesson.lesson_order).all()
    completed_lessons = {
        p.lesson_id for p in Progress.query.filter_by(student_id=user.id, course_id=course.id, completed=True).all()
    }
    completed_count, total_count, pct, is_complete = course_progress_stats(user.id, course)
    teacher = User.query.get(course.teacher_id)
    quizzes = Quiz.query.filter_by(course_id=course.id).all()
    quiz_results = {}
    for quiz in quizzes:
        best = (
            QuizResult.query.filter_by(student_id=user.id, quiz_id=quiz.id)
            .order_by(QuizResult.created_at.desc())
            .first()
        )
        quiz_results[quiz.id] = best
    cert = Certificate.query.filter_by(student_id=user.id, course_id=course.id).first()
    cert_eligible, missing_lessons, missing_quizzes = certificate_requirements(user, course)
    if not cert and cert_eligible:
        cert = check_and_issue_certificate(user, course)
    return render_template(
        "student/course_view.html",
        course=course,
        lessons=lessons,
        quizzes=quizzes,
        quiz_results=quiz_results,
        completed_lessons=completed_lessons,
        progress_pct=pct,
        completed_count=completed_count,
        total_count=total_count,
        is_complete=is_complete,
        teacher=teacher,
        certificate=cert,
        cert_eligible=cert_eligible,
        missing_lessons_count=len(missing_lessons),
        missing_quizzes_count=len(missing_quizzes),
    )


@app.route("/student/lesson/<int:lesson_id>")
@login_required("student")
def student_lesson_view(lesson_id):
    user = current_user()
    lesson = Lesson.query.get_or_404(lesson_id)
    course = Course.query.get(lesson.course_id)
    youtube_id = extract_youtube_id(lesson.youtube_url)

    prog = Progress.query.filter_by(student_id=user.id, lesson_id=lesson.id, completed=True).first()
    is_completed = prog is not None

    lessons = Lesson.query.filter_by(course_id=course.id).order_by(Lesson.lesson_order).all()
    idx = next((i for i, l in enumerate(lessons) if l.id == lesson.id), 0)
    prev_lesson = lessons[idx - 1] if idx > 0 else None
    next_lesson = lessons[idx + 1] if idx < len(lessons) - 1 else None
    completed_count, total_count, progress_pct, is_course_complete = course_progress_stats(user.id, course)
    return render_template(
        "student/lesson_view.html",
        lesson=lesson,
        course=course,
        youtube_id=youtube_id,
        prev_lesson=prev_lesson,
        next_lesson=next_lesson,
        is_completed=is_completed,
        progress_pct=progress_pct,
        completed_count=completed_count,
        total_count=total_count,
        is_course_complete=is_course_complete,
    )


@app.route("/student/lesson/<int:lesson_id>/complete", methods=["POST"])
@login_required("student")
def student_lesson_complete(lesson_id):
    user = current_user()
    lesson = Lesson.query.get_or_404(lesson_id)
    course = Course.query.get(lesson.course_id)
    existing = Progress.query.filter_by(student_id=user.id, lesson_id=lesson.id, completed=True).first()
    if existing:
        flash_t("flash_lesson_already", "info")
    else:
        mark_lesson_complete(user, lesson, course)
        flash_t("flash_lesson_done", "success", title=lesson.title)
    next_page = request.form.get("next") or request.referrer
    if next_page:
        return redirect(next_page)
    return redirect(url_for("student_lesson_view", lesson_id=lesson.id))


@app.route("/student/course/<int:course_id>/progress")
@login_required("student")
def student_course_progress(course_id):
    user = current_user()
    course = Course.query.get_or_404(course_id)
    completed_count, total_count, pct, is_complete = course_progress_stats(user.id, course)
    return jsonify(
        {
            "course_id": course_id,
            "completed": completed_count,
            "total": total_count,
            "percent": pct,
            "is_complete": is_complete,
            "status": "Курс завершён" if is_complete else "В процессе",
        }
    )


@app.route("/student/quiz/<int:quiz_id>", methods=["GET", "POST"])
@login_required("student")
def student_quiz(quiz_id):
    user = current_user()
    quiz = Quiz.query.get_or_404(quiz_id)
    course = Course.query.get(quiz.course_id)
    questions = Question.query.filter_by(quiz_id=quiz.id).all()
    if not questions:
        flash_t("flash_quiz_empty", "warning")
        return redirect(url_for("student_course_view", course_id=course.id))

    if request.method == "POST":
        score = 0
        total = len(questions)
        for q in questions:
            ans = request.form.get(f"answer_{q.id}", "").upper()
            if ans == q.correct_answer:
                score += 1
        percentage = round((score / total) * 100, 1)
        passed = percentage >= quiz.passing_score
        result = QuizResult(
            student_id=user.id,
            quiz_id=quiz.id,
            score=score,
            total=total,
            percentage=percentage,
            passed=passed,
        )
        db.session.add(result)
        if passed:
            db.session.add(
                Achievement(
                    user_id=user.id,
                    title="Тест пройден",
                    description=f"«{quiz.title}» — {percentage}%",
                    icon="trophy",
                )
            )
            notify(user.id, t("notify_quiz_pass", title=quiz.title, pct=percentage))
        else:
            notify(user.id, t("notify_quiz_fail", title=quiz.title, pct=percentage))
        db.session.commit()
        if passed:
            check_and_issue_certificate(user, course)
        return redirect(url_for("student_result", result_id=result.id))

    return render_template("student/quiz.html", quiz=quiz, course=course, questions=questions)


@app.route("/student/result/<int:result_id>")
@login_required("student")
def student_result(result_id):
    user = current_user()
    result = QuizResult.query.get_or_404(result_id)
    if result.student_id != user.id:
        flash_t("flash_no_access", "danger")
        return redirect(url_for("student_dashboard"))
    quiz = Quiz.query.get(result.quiz_id)
    course = Course.query.get(quiz.course_id)
    history = QuizResult.query.filter_by(student_id=user.id).order_by(QuizResult.created_at.desc()).limit(20).all()
    certificate = Certificate.query.filter_by(student_id=user.id, course_id=course.id).first()
    cert_eligible, missing_lessons, missing_quizzes = certificate_requirements(user, course)
    return render_template(
        "student/result.html",
        result=result,
        quiz=quiz,
        course=course,
        history=history,
        certificate=certificate,
        cert_eligible=cert_eligible,
        missing_lessons_count=len(missing_lessons),
        missing_quizzes_count=len(missing_quizzes),
    )


@app.route("/student/certificates")
@login_required("student")
def student_certificates():
    user = current_user()
    certs = Certificate.query.filter_by(student_id=user.id).order_by(Certificate.issued_at.desc()).all()
    enriched = []
    for cert in certs:
        course = Course.query.get(cert.course_id)
        teacher = User.query.get(course.teacher_id) if course else None
        enriched.append((cert, course, teacher))
    return render_template("student/certificate.html", certificates=enriched)


@app.route("/student/certificate/<int:cert_id>/download")
@login_required("student")
def download_certificate(cert_id):
    user = current_user()
    cert = Certificate.query.get_or_404(cert_id)
    if cert.student_id != user.id and user.role != "admin":
        flash_t("flash_no_access", "danger")
        return redirect(url_for("student_certificates"))
    pdf_path = UPLOAD_DIRS["certificates"] / f"{cert.certificate_code}.pdf"
    student = User.query.get(cert.student_id)
    course = Course.query.get(cert.course_id)
    teacher = User.query.get(course.teacher_id)
    verify_url = f"{get_verify_base_url()}/verify/{cert.certificate_code}"
    create_certificate_pdf(cert, student, course, teacher, verify_url, pdf_path)
    return send_file(pdf_path, as_attachment=True, download_name=f"certificate_{cert.certificate_code}.pdf")


@app.route("/verify/<code>")
def verify_certificate(code):
    cert = Certificate.query.filter_by(certificate_code=code).first()
    if not cert:
        return render_template("verify.html", valid=False)
    student = User.query.get(cert.student_id)
    course = Course.query.get(cert.course_id)
    teacher = User.query.get(course.teacher_id)
    return render_template(
        "verify.html",
        valid=True,
        cert=cert,
        student=student,
        course=course,
        teacher=teacher,
    )


@app.route("/notifications/read/<int:nid>", methods=["POST"])
@login_required()
def mark_notification_read(nid):
    user = current_user()
    n = Notification.query.get_or_404(nid)
    if n.user_id == user.id:
        n.is_read = True
        db.session.commit()
    return redirect(request.referrer or url_for("dashboard"))


@app.route("/notifications/read-all", methods=["POST"])
@login_required()
def mark_all_notifications_read():
    user = current_user()
    Notification.query.filter_by(user_id=user.id, is_read=False).update({"is_read": True})
    db.session.commit()
    return redirect(request.referrer or url_for("dashboard"))


def init_db():
    os.makedirs(BASE_DIR / "database", exist_ok=True)
    for folder in UPLOAD_DIRS.values():
        folder.mkdir(parents=True, exist_ok=True)
    db.create_all()
    migrate_db()
    if not User.query.filter_by(role="admin").first():
        admin = User(
            full_name="Администратор PolyStudy",
            email=app.config["ADMIN_EMAIL"],
            password=generate_password_hash(app.config["ADMIN_PASSWORD"]),
            role="admin",
            is_approved=True,
            status="active",
        )
        db.session.add(admin)
        db.session.commit()
    seed_physics_course()


if __name__ == "__main__":
    with app.app_context():
        init_db()

    from network import build_app_urls

    host = app.config["HOST"]
    port = app.config["PORT"]
    debug = app.config["DEBUG"]
    local_url, network_url = build_app_urls(host, port)

    if not app.config.get("CERTIFICATE_VERIFY_BASE"):
        app.config["CERTIFICATE_VERIFY_BASE"] = network_url

    print("=" * 56)
    print("  PolyStudy zapuschen / запущен")
    print(f"  Na etom PK / На этом ПK:     {local_url}")
    print(f"  V seti / V lokalnoy seti:  {network_url}")
    print("  Dlya telefonov i drugih PK v toy zhe Wi-Fi ispolzuyte vtoroy adres.")
    if port == 443:
        print("  Port 443: zapusk ot imeni administratora (Windows) ili cherez Nginx reverse proxy.")
    else:
        print(f"  Esli ne rabotaet: otkroyte port {port} v brandmauere Windows (run.ps1 ot admin).")
    print("=" * 56)

    try:
        app.run(debug=debug, host=host, port=port, use_reloader=debug)
    except OSError as exc:
        err = str(exc).lower()
        if port in (443, 80, 1024) or "permission" in err or "access" in err or "denied" in err:
            print()
            print("OSHIBKA: ne udalos zapustit server na portu", port)
            print("Port 443 (i porty < 1024) trebuyut prav administratora (Windows) ili root (Linux).")
            print("Varianty:")
            print("  1) Zapustite terminal ot imeni administratora")
            print("  2) Ukazhite FLASK_PORT=5000 v .env dlya lokalnoy razrabotki")
            print("  3) Ispolzuyte Nginx/IIS kak reverse proxy na 443 -> vnutrenniy port")
            print()
        raise SystemExit(1) from exc
