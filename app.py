from flask import Flask, request, render_template, url_for
from datetime import datetime
from pathlib import Path

from sqlalchemy.orm.attributes import HISTORY_BLANK
from werkzeug.utils import redirect

app = Flask(__name__)


LINES_FILE = Path("lines.txt")
HISTORY_FILE = Path("history.txt")


def load_lines():
    if not LINES_FILE.exists():
        return []

    loading_lines = LINES_FILE.read_text()
    return loading_lines.splitlines()


def save_lines(raw):
    # saving_line = LINES_FILE.write_text(raw)
    with LINES_FILE.open("a", encoding="utf-8") as f:
        f.write(raw + "\n")


def load_history():
    loading_history = HISTORY_FILE.read_text()
    return loading_history.splitlines()


def save_history():
    history = datetime.now().strftime("%Y-%m-%d %H:%M")
    with HISTORY_FILE.open("a", encoding="utf-8") as f:
        f.write(history + "\n")




@app.get("/")
def index():
    lines = load_lines()
    history = load_history()

    pairs =  list(zip(lines[::-1], history[::-1]))

    return render_template("index.html", lines=lines, history=history, pairs=pairs)


@app.post("/save")
def save():
    raw = request.form.get("line")

    save_history()
    save_lines(raw)

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
