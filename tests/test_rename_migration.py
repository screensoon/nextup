"""Installs made before the rename to Screen Soon keep working."""
import importlib
import json
import os
import sqlite3

from app import config, db, transfer

def test_old_environment_names_still_count(monkeypatch):
    for name in ("DATA_DIR", "PORT", "HOST", "HTTPS_ONLY"):
        monkeypatch.delenv(f"SCREENSOON_{name}", raising=False)
    monkeypatch.setenv("NEXTUP_PORT", "9123")
    monkeypatch.setenv("NEXTUP_DATA_DIR", "/old")
    try:
        reloaded = importlib.reload(config)
        assert reloaded.PORT == 9123 and reloaded.DATA_DIR == "/old"
        monkeypatch.setenv("SCREENSOON_PORT", "9456")
        assert importlib.reload(config).PORT == 9456
    finally:
        monkeypatch.undo()
        importlib.reload(config)

def test_the_old_database_file_is_renamed_with_its_data(app, data_dir):
    for leftover in data_dir.glob("screensoon.db*"):
        leftover.unlink()
    old = data_dir / "nextup.db"
    conn = sqlite3.connect(old)
    conn.execute("CREATE TABLE marker (n INTEGER)")
    conn.execute("INSERT INTO marker VALUES (7)")
    conn.commit()
    conn.close()
    (data_dir / "nextup.db-wal").write_bytes(b"")
    with app.app_context():
        db.connect().close()
    assert not old.exists() and not (data_dir / "nextup.db-wal").exists()
    kept = sqlite3.connect(data_dir / "screensoon.db")
    assert kept.execute("SELECT n FROM marker").fetchone() == (7,)
    kept.close()

def test_a_new_database_is_never_replaced_by_an_old_one(app, data_dir):
    (data_dir / "screensoon.db").write_bytes(b"")
    (data_dir / "nextup.db").write_bytes(b"old")
    with app.app_context():
        db._adopt_old_database()
    assert (data_dir / "nextup.db").read_bytes() == b"old"

def test_a_backup_made_before_the_rename_restores(app):
    payload = {"format": "nextup-backup", "version": 1, "data": {}}
    transfer._check(payload)

def test_the_saved_mail_name_follows_the_rename_only_when_untouched(app):
    from app import secretstore
    with app.app_context():
        secretstore.set("mail_from_name", "Nextup")
        db.init_db()
        assert secretstore.get("mail_from_name") == "Screen Soon"
        secretstore.set("mail_from_name", "My telly")
        db.init_db()
        assert secretstore.get("mail_from_name") == "My telly"
