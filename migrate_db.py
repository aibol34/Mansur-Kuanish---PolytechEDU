from sqlalchemy import inspect, text

from models import User, db


def _column_exists(insp, table, column):
    if table not in insp.get_table_names():
        return False
    return column in {c["name"] for c in insp.get_columns(table)}


def _add_column_if_missing(conn, insp, table, column, ddl):
    if not _column_exists(insp, table, column):
        conn.execute(text(ddl))


def migrate_db():
    insp = inspect(db.engine)

    with db.engine.begin() as conn:
        _add_column_if_missing(conn, insp, "users", "is_approved", "ALTER TABLE users ADD COLUMN is_approved BOOLEAN DEFAULT 1")
        _add_column_if_missing(conn, insp, "users", "status", "ALTER TABLE users ADD COLUMN status VARCHAR(20) DEFAULT 'active'")
        _add_column_if_missing(conn, insp, "lessons", "description", "ALTER TABLE lessons ADD COLUMN description TEXT")
        _add_column_if_missing(conn, insp, "lessons", "video_description", "ALTER TABLE lessons ADD COLUMN video_description TEXT")
        _add_column_if_missing(conn, insp, "progress", "completed_at", "ALTER TABLE progress ADD COLUMN completed_at DATETIME")

    User.query.filter(User.is_approved.is_(None)).update({"is_approved": True}, synchronize_session=False)
    User.query.filter(User.status.is_(None)).update({"status": "active"}, synchronize_session=False)
    User.query.filter_by(role="admin").update({"is_approved": True, "status": "active"}, synchronize_session=False)
    User.query.filter_by(role="student").update({"is_approved": True, "status": "active"}, synchronize_session=False)
    db.session.commit()
