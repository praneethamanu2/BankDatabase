from flask import Flask, render_template, request, redirect, session
from flask_mysqldb import MySQL
import MySQLdb.cursors

app = Flask(__name__)
app.secret_key = 'Omsairam@123'

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Omsairam@123'
app.config['MYSQL_DB'] = 'CS631_BANK'

mysql = MySQL(app)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute("SELECT * FROM User WHERE Username = %s AND Password = %s", (username, password))
    user = cursor.fetchone()
    cursor.close()

    if user:
        session['user'] = username
        return redirect('/dashboard')
    else:
        return render_template('login.html', error='Invalid Credentials')

@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return render_template('dashboard.html')
    return redirect('/')

@app.route('/customers')
def customers():
    if 'user' not in session:
        return redirect('/')
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM Customer")
    data = cur.fetchall()
    cur.close()
    return render_template("customers.html", customers=data)

@app.route('/transactions')
def transactions():
    if 'user' not in session:
        return redirect('/')
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM Transaction ORDER BY Date DESC LIMIT 5")
    transactions = cur.fetchall()
    cur.close()
    return render_template("transactions.html", transactions=transactions)

@app.route('/loans')
def loans():
    if 'user' not in session:
        return redirect('/')
    
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM Loan")
        data = cur.fetchall()
        cur.close()
        return render_template("loans.html", loans=data)
    except Exception as e:
        return f"Error: {e}"





@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=False)
