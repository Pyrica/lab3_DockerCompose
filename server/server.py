from flask import Flask, send_file

app = Flask(__name__)


@app.route('/')
def index():
    return "Сервер запущен! Перейдите на /file чтобы получить текст."


@app.route('/file')
def send_text():
    return send_file("message.txt", as_attachment=False)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
