import os
from flask import Flask,request, jsonify
from flask_cors import CORS
import psycopg2
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

DATABASE_URL = os.getenv("DATABASE_URL")


def get_db_connection():
    return psycopg2.connect(DATABASE_URL)


@app.route('/',methods=['GET'])
def defualt_fun():
    return "SERVER IS RUNNING PROPERLY.....!"

# -----------------------USERS TABLE API'S----------------------------

@app.route('/users',methods=['POST'])
def create_users():
    data = request.json
    name = data.get('name')
    email = data.get('email')

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("insert into users(name,email) values(%s , %s) RETURNING id",(name,email))

    user_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"id":user_id, "name":name, "email":email})


@app.route('/users',methods=['GET'])
def get_users():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("select id,name,email from users")
    users = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify([
        {"id": u[0], "name": u[1], "email": u[2]}
        for u in users
    ])

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    name = data.get('name')
    email = data.get('email')

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE users
        SET name = %s, email = %s
        WHERE id = %s
        RETURNING id, name, email;
    """, (name, email, user_id))

    updated_user = cur.fetchone()
    conn.commit()

    cur.close()
    conn.close()

    if updated_user:
        return jsonify({
            "id": updated_user[0],
            "name": updated_user[1],
            "email": updated_user[2]
        })
    else:
        return jsonify({"error": "User not found"}), 404
    
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM users WHERE id = %s RETURNING id;", (user_id,))
    deleted = cur.fetchone()

    conn.commit()
    cur.close()
    conn.close()

    if deleted:
        return jsonify({"message": f"User {user_id} deleted successfully"})
    else:
        return jsonify({"error": "User not found"}), 404
    

# -----------------------------STUDENT TABLE API's--------------------------------
@app.route('/students', methods=['POST'])
def createstudent():
    data = request.json

    fname = data.get('first_name')
    lname = data.get('last_name')
    dob = data.get('dob')
    email = data.get('email')
    enrollment = data.get('enrollment')

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO student 
        (first_name, last_name, date_of_birth, enrollment_date, email)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING student_id
    """, (fname, lname, dob, enrollment, email))

    student_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({
        "id": student_id,
        "first_name": fname,
        "last_name": lname,
        "email": email
    })
    

@app.route('/students', methods=['GET'])
def get_students():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            student_id,
            first_name,
            last_name,
            date_of_birth,
            email,
            enrollment_date
        FROM student
    """)

    students = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify([
        {
            "student_id": s[0],
            "first_name": s[1],
            "last_name": s[2],
            "date_of_birth": s[3],
            "email": s[4],
            "enrollment_date": s[5]
        }
        for s in students
    ])


if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=3000)