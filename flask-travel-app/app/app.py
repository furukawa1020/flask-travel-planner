import requests
from flask import Flask, abort, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

YOLP_API_KEY = 'YOUR_YOLP_API_KEY'

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def get_places_from_yolp_api(query, latitude="35.6895", longitude="139.6917", radius=5000):
    url = (
        f"https://map.yahooapis.jp/search/local/V1/localSearch"
        f"?appid={YOLP_API_KEY}&query={query}&lat={latitude}&lon={longitude}&dist={radius}&output=json"
    )
    response = requests.get(url)
    results = response.json().get('Feature', [])
    
    places = []
    for result in results:
        place = {
            "name": result['Name'],
            "address": result['Property']['Address']
        }
        places.append(place)
    
    return places

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    favorite = request.form['favorite'].strip()
    if not favorite:
        favorite = '観光地'
    places = get_places_from_yolp_api(favorite)
    return render_template('result.html', favorite=favorite, places=places)

@app.route('/mypage')
def mypage():
    conn = get_db_connection()
    favorites = conn.execute('SELECT * FROM favorites').fetchall()
    conn.close()
    return render_template('mypage.html', favorites=favorites)

@app.route('/save', methods=['POST'])
def save():
    favorite = request.form['favorite']
    conn = get_db_connection()
    conn.execute('INSERT INTO favorites (favorite) VALUES (?)', (favorite,))
    conn.commit()
    conn.close()
    return redirect(url_for('mypage'))

if __name__ == '__main__':
    app.run(debug=True)
@app.route('/plans')
def plans():
    conn = get_db_connection()
    plans = conn.execute('SELECT * FROM plans').fetchall()
    conn.close()
    return render_template('result.html', plans=plans)

@app.route('/plan/<int:plan_id>')
def plan_detail(plan_id):
    conn = get_db_connection()
    plan = conn.execute('SELECT * FROM plans WHERE id = ?', (plan_id,)).fetchone()
    conn.close()
    if plan is None:
        abort(404)
    return render_template('plan_detail.html', plan=plan)
