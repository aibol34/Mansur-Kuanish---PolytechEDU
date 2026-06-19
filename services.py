import json
import re
import secrets
from io import BytesIO
from pathlib import Path

import qrcode
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas

from config import BASE_DIR, Config

CERTIFICATE_FONTS_DIR = BASE_DIR / "static" / "fonts"
_CERTIFICATE_FONTS_REGISTERED = False


def _register_certificate_fonts():
    """Register Unicode TTF fonts for PDF (ru/kk/en)."""
    global _CERTIFICATE_FONTS_REGISTERED
    if _CERTIFICATE_FONTS_REGISTERED:
        return

    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont

    font_map = (
        ("CertRegular", ("DejaVuSans.ttf", "NotoSans-Regular.ttf")),
        ("CertBold", ("DejaVuSans-Bold.ttf", "NotoSans-Bold.ttf")),
        ("CertOblique", ("DejaVuSans-Oblique.ttf", "NotoSans-Italic.ttf")),
    )

    for font_name, filenames in font_map:
        for filename in filenames:
            font_path = CERTIFICATE_FONTS_DIR / filename
            if font_path.is_file() and font_path.stat().st_size > 1024:
                pdfmetrics.registerFont(TTFont(font_name, str(font_path)))
                break
        else:
            raise FileNotFoundError(
                f"Шрифт для сертификата не найден в {CERTIFICATE_FONTS_DIR}. "
                f"Добавьте DejaVuSans.ttf или NotoSans-Regular.ttf"
            )

    _CERTIFICATE_FONTS_REGISTERED = True


def generate_certificate_code(cert_id=None):
    if cert_id is not None:
        return f"PS-{cert_id:06d}"
    return f"PS-{secrets.token_hex(4).upper()}"


def extract_youtube_id(url):
    if not url:
        return None
    patterns = [
        r"(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/)([\w-]{11})",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def build_course_materials_text(lessons):
    parts = []
    for lesson in lessons:
        block = [f"## {lesson.title}"]
        if lesson.content:
            block.append(lesson.content)
        if lesson.youtube_url:
            block.append(f"YouTube: {lesson.youtube_url}")
        parts.append("\n".join(block))
    return "\n\n".join(parts)[:12000]


def generate_quiz_with_openai(materials_text, num_questions, api_key, model):
    if not api_key:
        return None, "OpenAI API ключ не настроен. Укажите OPENAI_API_KEY в .env"

    try:
        from openai import OpenAI

        client = OpenAI(api_key=api_key)
        prompt = f"""На основе ТОЛЬКО следующих учебных материалов курса создай ровно {num_questions} тестовых вопросов.
Каждый вопрос: один правильный ответ из четырёх вариантов (A, B, C, D).
Отвечай ТОЛЬКО валидным JSON-массивом без markdown:
[
  {{
    "question": "текст вопроса",
    "option_a": "вариант A",
    "option_b": "вариант B",
    "option_c": "вариант C",
    "option_d": "вариант D",
    "correct_answer": "A"
  }}
]

Материалы курса:
{materials_text}
"""
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "Ты помощник для создания тестов по учебным материалам. Отвечай только JSON."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.4,
        )
        content = response.choices[0].message.content.strip()
        if content.startswith("```"):
            content = re.sub(r"^```(?:json)?\s*", "", content)
            content = re.sub(r"\s*```$", "", content)
        data = json.loads(content)
        if not isinstance(data, list):
            return None, "Некорректный формат ответа AI"
        cleaned = []
        for item in data[:num_questions]:
            ans = str(item.get("correct_answer", "A")).upper().strip()
            if ans not in ("A", "B", "C", "D"):
                ans = "A"
            cleaned.append(
                {
                    "question": item.get("question", ""),
                    "option_a": item.get("option_a", ""),
                    "option_b": item.get("option_b", ""),
                    "option_c": item.get("option_c", ""),
                    "option_d": item.get("option_d", ""),
                    "correct_answer": ans,
                }
            )
        return cleaned, None
    except json.JSONDecodeError:
        return None, "Не удалось разобрать JSON от OpenAI"
    except Exception as exc:
        return None, str(exc)


def _draw_certificate_background(c, width, height):
    """Light premium background with subtle gradient bands."""
    from reportlab.lib.colors import HexColor

    c.setFillColor(HexColor("#F1F5F9"))
    c.rect(0, 0, width, height, fill=1, stroke=0)

    c.setFillColor(HexColor("#E0F2FE"))
    c.rect(0, height * 0.55, width, height * 0.45, fill=1, stroke=0)

    c.setFillColor(HexColor("#EDE9FE"))
    try:
        c.setFillAlpha(0.35)
        c.circle(width * 0.12, height * 0.82, 4 * cm, fill=1, stroke=0)
        c.circle(width * 0.88, height * 0.18, 3.5 * cm, fill=1, stroke=0)
        c.setFillAlpha(1)
    except Exception:
        pass


def _draw_certificate_frame(c, width, height):
    """Decorative double border with center divider."""
    margin = 1.0 * cm
    inner = 0.3 * cm
    gold = colors.HexColor("#C9A227")
    navy = colors.HexColor("#0B1F3A")
    cyan = colors.HexColor("#0891B2")

    _draw_certificate_background(c, width, height)

    c.setFillColor(navy)
    c.rect(0, 0, width, 0.9 * cm, fill=1, stroke=0)
    c.rect(0, height - 0.9 * cm, width, 0.9 * cm, fill=1, stroke=0)

    c.setStrokeColor(gold)
    c.setLineWidth(2.2)
    c.roundRect(margin, margin, width - 2 * margin, height - 2 * margin, 12, fill=0, stroke=1)

    c.setStrokeColor(cyan)
    c.setLineWidth(0.7)
    c.roundRect(
        margin + inner,
        margin + inner,
        width - 2 * margin - 2 * inner,
        height - 2 * margin - 2 * inner,
        10,
        fill=0,
        stroke=1,
    )

    mid_x = width / 2
    c.setStrokeColor(colors.HexColor("#CBD5E1"))
    c.setLineWidth(0.5)
    c.line(mid_x, margin + 1.2 * cm, mid_x, height - margin - 1.2 * cm)


def _wrap_centered(c, text, x, y, max_width, font_name, font_size, leading=None):
    from reportlab.lib.utils import simpleSplit

    leading = leading or font_size * 1.25
    lines = simpleSplit(text, font_name, font_size, max_width)
    for line in lines:
        c.setFont(font_name, font_size)
        c.drawCentredString(x, y, line)
        y -= leading
    return y


def create_certificate_pdf(cert, student, course, teacher, verify_url, output_path):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    _register_certificate_fonts()

    from reportlab.lib.utils import ImageReader

    width, height = landscape(A4)
    c = canvas.Canvas(str(output_path), pagesize=landscape(A4))
    _draw_certificate_frame(c, width, height)

    navy = colors.HexColor("#0B1F3A")
    gold = colors.HexColor("#C9A227")
    cyan = colors.HexColor("#0891B2")
    muted = colors.HexColor("#64748B")
    issued = cert.issued_at.strftime("%d.%m.%Y")
    score = f"{cert.score_percent:.1f}%"
    col_w = (width - 4 * cm) / 2
    left_x = 2 * cm + col_w / 2
    right_x = width / 2 + col_w / 2

    c.setFillColor(cyan)
    c.setFont("CertBold", 10)
    c.drawCentredString(width / 2, height - 2.15 * cm, "PolyStudy")

    y = height - 3.4 * cm
    c.setFillColor(gold)
    c.setFont("CertBold", 22)
    c.drawCentredString(left_x, y, "СЕРТИФИКАТ")
    y -= 0.9 * cm
    c.setFillColor(navy)
    c.setFont("CertRegular", 11)
    c.drawCentredString(left_x, y, "Осы сертификат")
    y -= 1.0 * cm
    c.setFont("CertBold", 18)
    y = _wrap_centered(c, student.full_name, left_x, y, col_w - 0.8 * cm, "CertBold", 18, 22)
    y -= 0.35 * cm
    c.setFont("CertRegular", 11)
    kz_course = f"«{course.title}» курсын сәтті аяқтағанын растайды."
    y = _wrap_centered(c, kz_course, left_x, y, col_w - 0.8 * cm, "CertRegular", 11, 14)
    y -= 0.5 * cm
    c.setFont("CertRegular", 10)
    c.drawCentredString(left_x, y, f"Нәтиже: {score}")
    y -= 0.55 * cm
    c.drawCentredString(left_x, y, f"Берілген күні: {issued}")
    y -= 0.55 * cm
    c.drawCentredString(left_x, y, f"Сертификат коды: {cert.certificate_code}")

    y = height - 3.4 * cm
    c.setFillColor(gold)
    c.setFont("CertBold", 22)
    c.drawCentredString(right_x, y, "СЕРТИФИКАТ")
    y -= 0.9 * cm
    c.setFillColor(navy)
    c.setFont("CertRegular", 11)
    y = _wrap_centered(
        c, "Настоящий сертификат подтверждает, что", right_x, y, col_w - 0.8 * cm, "CertRegular", 11, 14
    )
    y -= 0.25 * cm
    c.setFont("CertBold", 18)
    y = _wrap_centered(c, student.full_name, right_x, y, col_w - 0.8 * cm, "CertBold", 18, 22)
    y -= 0.25 * cm
    c.setFont("CertRegular", 11)
    y = _wrap_centered(
        c, f"успешно завершил(а) курс «{course.title}».", right_x, y, col_w - 0.8 * cm, "CertRegular", 11, 14
    )
    y -= 0.5 * cm
    c.setFont("CertRegular", 10)
    c.drawCentredString(right_x, y, f"Результат: {score}")
    y -= 0.55 * cm
    c.drawCentredString(right_x, y, f"Дата выдачи: {issued}")
    y -= 0.55 * cm
    c.drawCentredString(right_x, y, f"Код сертификата: {cert.certificate_code}")

    footer_y = 2.2 * cm
    c.setStrokeColor(gold)
    c.setLineWidth(0.6)
    c.line(2.5 * cm, footer_y + 0.9 * cm, 7.5 * cm, footer_y + 0.9 * cm)
    c.line(width - 7.5 * cm, footer_y + 0.9 * cm, width - 2.5 * cm, footer_y + 0.9 * cm)

    c.setFillColor(navy)
    c.setFont("CertRegular", 9)
    c.drawCentredString(5 * cm, footer_y + 0.55 * cm, teacher.full_name)
    c.drawCentredString(width - 5 * cm, footer_y + 0.55 * cm, "PolyStudy Administration")

    c.setFillColor(muted)
    c.setFont("CertRegular", 7)
    c.drawCentredString(5 * cm, footer_y + 0.2 * cm, "Оқытушы / Преподаватель")
    c.drawCentredString(width - 5 * cm, footer_y + 0.2 * cm, "Әкімшілік / Администрация")

    qr = qrcode.make(verify_url)
    buf = BytesIO()
    qr.save(buf, format="PNG")
    buf.seek(0)
    qr_size = 2.8 * cm
    c.drawImage(ImageReader(buf), width / 2 - qr_size / 2, 1.5 * cm, qr_size, qr_size)
    c.setFont("CertRegular", 7)
    c.drawCentredString(width / 2, 1.15 * cm, "QR тексеру / Проверка по QR")

    c.save()
    return output_path


def delete_course(course):
    """Remove course and all related student data (progress, results, certificates)."""
    from models import Certificate, Progress, QuizResult, db

    quiz_ids = [q.id for q in course.quizzes]
    if quiz_ids:
        QuizResult.query.filter(QuizResult.quiz_id.in_(quiz_ids)).delete(synchronize_session=False)
    Progress.query.filter_by(course_id=course.id).delete(synchronize_session=False)
    Certificate.query.filter_by(course_id=course.id).delete(synchronize_session=False)
    db.session.delete(course)
