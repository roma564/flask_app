from flask import Flask
import random

app = Flask(__name__)
counter = 0

messages = [
    "🚀 Ти перший на цій сторінці!",
    "😎 Flask рулить!",
    "🍕 Час для піци!",
    "🐍 Python каже: привіт!",
    "🔥 Ти зробив ще один клік!"
]

@app.route("/")
def hello():
    global counter
    counter += 1
    msg = random.choice(messages)
    return f"Цю сторінку відвідали {counter} разів!<br>{msg} UPDATE"
    

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
