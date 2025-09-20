from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Привет! Это мой первый сайт. ИншаАллах тут скоро будет мессенджер!"

if __name__ == '__main__':
    # host="0.0.0.0" — чтобы принимать запросы извне
    app.run(host="0.0.0.0", port=5000)