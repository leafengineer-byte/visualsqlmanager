from flask import Flask, render_template, request, redirect
import mysql.connector

# Initialize Flask app
app = Flask(__name__)

# Connect to MySQL Database
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="abc@1234",  # change this to your MySQL password
    database="db_project"
)
cursor = db.cursor()

# Home Page
@app.route('/')
def index():
    return render_template('index.html')


#  CREATE TABLE
@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        table_name = request.form['table_name']
        columns = request.form['columns']
        try:
            query = f"CREATE TABLE {table_name} ({columns})"
            cursor.execute(query)
            db.commit()
            msg = f"Table '{table_name}' created successfully!"
        except Exception as e:
            msg = f"Error: {e}"
        return render_template('create.html', msg=msg)
    return render_template('create.html')


# INSERT DATA
@app.route('/insert', methods=['GET', 'POST'])
def insert():
    if request.method == 'POST':
        table = request.form['table']
        columns = request.form['columns']
        values = request.form['values']
        try:
            query = f"INSERT INTO {table} ({columns}) VALUES ({values})"
            cursor.execute(query)
            db.commit()
            msg = f"Data inserted successfully into '{table}'!"
        except Exception as e:
            msg = f"Error: {e}"
        return render_template('insert.html', msg=msg)
    return render_template('insert.html')


# UPDATE DATA
@app.route('/update', methods=['GET', 'POST'])
def update():
    if request.method == 'POST':
        table = request.form['table']
        set_clause = request.form['set_clause']
        condition = request.form['condition']
        try:
            query = f"UPDATE {table} SET {set_clause} WHERE {condition}"
            cursor.execute(query)
            db.commit()
            msg = f"Data updated successfully in '{table}'!"
        except Exception as e:
            msg = f"Error: {e}"
        return render_template('update.html', msg=msg)
    return render_template('update.html')


# DELETE DATA
@app.route('/delete', methods=['GET', 'POST'])
def delete():
    if request.method == 'POST':
        table = request.form['table']
        condition = request.form['condition']
        try:
            query = f"DELETE FROM {table} WHERE {condition}"
            cursor.execute(query)
            db.commit()
            msg = f"Record deleted successfully from '{table}'!"
        except Exception as e:
            msg = f"Error: {e}"
        return render_template('delete.html', msg=msg)
    return render_template('delete.html')


# SELECT DATA
@app.route('/select', methods=['GET', 'POST'])
def select():
    data = None
    msg = None
    if request.method == 'POST':
        table = request.form['table']
        try:
            query = f"SELECT * FROM {table}"
            cursor.execute(query)
            data = cursor.fetchall()
            msg = f"Data fetched successfully from '{table}'!"
        except Exception as e:
            msg = f"Error: {e}"
    return render_template('select.html', data=data, msg=msg)


# Run the app
if __name__ == "__main__":
    app.run(debug=True)
