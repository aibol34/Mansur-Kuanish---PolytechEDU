"""Reset demo teacher passwords to Teacher@2024."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from werkzeug.security import generate_password_hash  # noqa: E402

from app import app, db  # noqa: E402
from models import User  # noqa: E402

DEMO_PASSWORD = "Teacher@2024"

with app.app_context():
    teachers = User.query.filter_by(role="teacher").order_by(User.email).all()
    updated = 0
    for user in teachers:
        if not user.email.endswith("@polytechedu.kz"):
            continue
        user.password = generate_password_hash(DEMO_PASSWORD)
        user.is_approved = True
        user.status = "active"
        user.is_blocked = False
        updated += 1
        print(f"OK  {user.email}")
    db.session.commit()
    print(f"\nUpdated {updated} teachers -> {DEMO_PASSWORD}")
