"""Seed 25 demo students for PolytechEDU / PolyStudy."""
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE))

from werkzeug.security import generate_password_hash

from app import app
from models import User, db

STUDENTS = [
    "Абдиев Тимур",
    "Абилхан Алибек",
    "Абылхан Гүлім",
    "Ақылбаева Айгерім",
    "Бақытқызы Жұлдыз",
    "Дүйсебай Әмина",
    "Исмайлова Фируза",
    "Кадаржан Әбіл Мансур",
    "Кеңес Абай",
    "Қажымұрат Ернұр",
    "Қайынбек Ақсезім",
    "Қызайбек Айдана",
    "Наурызбек Бекжан",
    "Нурахимов Куаныш",
    "Сейлхан Айпара",
    "Сейсенәлі Арлан",
    "Сейткарим Ақнұр",
    "Сламғали Акимғали",
    "Суюнова Ұлдана",
    "Тлеуберген Ерасыл",
    "Тоқтарбек Мерей",
    "Тулебай Асель",
    "Файзуллаева Аяулым",
    "Хасанов Алим",
    "Хусаинов Шахрух",
]

DEFAULT_PASSWORD = "student123"


def seed_students():
    password_hash = generate_password_hash(DEFAULT_PASSWORD)
    added = 0
    skipped = 0

    with app.app_context():
        for index, full_name in enumerate(STUDENTS, start=1):
            email = f"student{index:02d}@polytechedu.kz"
            existing = User.query.filter_by(email=email).first()
            if existing:
                skipped += 1
                continue

            db.session.add(
                User(
                    full_name=full_name,
                    email=email,
                    password=password_hash,
                    role="student",
                    is_approved=True,
                    status="active",
                )
            )
            added += 1

        if added:
            db.session.commit()

    return added, skipped


def main():
    added, skipped = seed_students()
    print(f"Добавлено студентов: {added}")
    print(f"Пропущено (уже существуют): {skipped}")
    print(f"Всего в списке: {len(STUDENTS)}")
    print(f"Пароль для всех новых: {DEFAULT_PASSWORD}")
    print("Email: student01@polytechedu.kz … student25@polytechedu.kz")


if __name__ == "__main__":
    main()
