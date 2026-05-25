from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('coffee.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    coffees = conn.execute('SELECT * FROM coffees').fetchall()
    conn.close()
    return render_template('index.html', coffees=coffees)

@app.route('/vote/<int:coffee_id>', methods=['POST'])
def vote(coffee_id):
    conn = get_db_connection()
    conn.execute('UPDATE coffees SET votes = votes + 1 WHERE id = ?', (coffee_id,))
    conn.commit()
    new_votes = conn.execute('SELECT votes FROM coffees WHERE id = ?', (coffee_id,)).fetchone()['votes']
    conn.close()
    return jsonify({'votes': new_votes})

if __name__ == '__main__':
    app.run(debug=True)
