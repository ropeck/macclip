#!/usr/bin/env python3
from flask import Flask, request, abort
import subprocess, sqlite3, time, os

TOKEN = os.environ.get("CLIP_TOKEN")
DB = os.path.expanduser("~/.local/share/macclip/history.sqlite3")

app = Flask(__name__)


def init_db():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    with sqlite3.connect(DB) as db:
        db.execute("""
        create table if not exists clips (
          id integer primary key autoincrement,
          ts real not null,
          source text,
          text text not null
        )
        """)


@app.post("/clip")
def clip():
    if request.headers.get("Authorization") != f"Bearer {TOKEN}":
        abort(401)
    data = request.get_json(force=True)
    text = data.get("text", "")
    source = data.get("source", "mac")
    if not text.strip():
        return {"ok": False, "reason": "empty"}
    with sqlite3.connect(DB) as db:
        db.execute(
            "insert into clips(ts, source, text) values (?, ?, ?)",
            (time.time(), source, text)
        )
    subprocess.run(["wl-copy"], input=text.encode(), check=True)
    return {"ok": True}


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8765)
