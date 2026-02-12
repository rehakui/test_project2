from flask import Flask, request, render_template, url_for
from datetime import datetime
from pathlib import Path

from sqlalchemy.orm.attributes import HISTORY_BLANK

app = Flask(__name__)


LINES_FILE = Path("lines.txt")
HISTORY_FILE = Path("history.txt")


def load_lines():
    if not LINES_FILE.exists():
        return []

    loading_lines = LINES_FILE.read_text()
    return loading_lines.splitlines()


def save_lines():
    saving_lines = LINES_FILE.write_text()
    # with LINES_FILE.open("a", encoding="utf-8") as f:
    #     f.write(raw)


def load_history():
    pass


def save_history():
    history = datetime.now().strftime("%Y-%m-%d %H:%M")




@app.get("/")
def index():
    return render_template("index.html")


@app.post("/save")
def save():
    raw = request.form.get("line")

    save_history()
    save_lines(raw)


if __name__ == "__main__":
    app.run(debug=True)
