from flask import Flask, render_template
import sqlite3

app = Flask(__name__)


def get_db_connection():
    conn = sqlite3.connect('base.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    deportes = conn.execute('SELECT * FROM deporte').fetchall()
    conn.close()
    return render_template('index.html', deportes=deportes)

if __name__ == '__main__':
    app.run(debug=True)
