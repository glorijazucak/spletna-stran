from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/form-test/')
def form_test():
    return render_template('form_test.html', info_text="Vnesite svoje podatke")


@app.route('/form-submit/', methods=['GET', 'POST'])
def form_submit():
     if request.method == 'POST':
        uporabnisko_ime = request.form.get("username")
        geslo = request.form.get("geslo")
        print(uporabnisko_ime, geslo)
    
        conn = get_db_connection()
        cursor = conn.cursor()
    
        cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (uporabnisko_ime, geslo))
        user = cursor.fetchone()
    
        if user:
            return "Prijava uspešna!"
        else:
            return render_template('form_test.html', info_text="Napaka pri prijavi")
        
        return render_template('form_test.html')


@app.route('/view_db')
def view_db():
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    cursor.execute("select * from contacts;")
    return cursor.fetchall()

    
@app.route('/registracija/', methods=['GET', 'POST'])
def registracija():
    if request.method == 'POST':
        uporabnisko_ime = request.form.get("username")
        geslo = request.form.get("geslo")

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE username = ?", (uporabnisko_ime,))
        existing_user = cursor.fetchone()

        if existing_user:
            return render_template('registracija.html', info_text="Uporabniško ime že obstaja.")
        else:
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (uporabnisko_ime, geslo))
            conn.commit()
            return "Registracija uspešna!"

    return render_template('registracija.html')

@app.route('/registracija-submit/', methods=['POST'])
def registracija_submit():
    uporabnisko_ime = request.form.get("username")
    geslo = request.form.get("geslo")
    
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    
    insert_command = 'INSERT INTO contacts(first_name, last_name) VALUES("'+uporabnisko_ime+'", "'+geslo+'")'
    
    cursor.execute(insert_command, (uporabnisko_ime, geslo))
    conn.commit()
    return "V izdelavi"
    
    
app.run(debug=True)
