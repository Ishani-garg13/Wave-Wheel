from flask import Flask, render_template
import subprocess
import sys
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route("/")
def home():
    return render_template("index1.html")

@app.route("/start-game")
def start_game():
    game_path = os.path.join(BASE_DIR, "game.py")
    subprocess.Popen([sys.executable, game_path], cwd=BASE_DIR)
    return "Game Started"

if __name__ == "__main__":
    app.run(debug=True)
