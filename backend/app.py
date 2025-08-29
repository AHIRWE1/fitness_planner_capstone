from flask import Flask, jsonify
from backend.database import init_db, SessionLocal
from backend.models import User

# Initialize DB
init_db()

app = Flask(__name__)

# Route to list all users
@app.route("/users")
def get_users():
    session = SessionLocal()
    users = session.query(User).all()
    session.close()
    return jsonify([{"id": u.id, "username": u.username, "email": u.email} for u in users])

# Route to add a test user
@app.route("/add_test_user")
def add_test_user():
    session = SessionLocal()
    test_user = User(username="testuser", email="test@example.com", password="password123")
    session.add(test_user)
    session.commit()
    session.close()
    return jsonify({"message": "Test user added!"})

if __name__ == "__main__":
    app.run(debug=True)
