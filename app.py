
import os
from datetime import datetime

from dotenv import load_dotenv
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import URL, or_

# Load environment variables
load_dotenv()

# Initialize Flask
app = Flask(__name__)

app.config["SECRET_KEY"] = os.getenv(
    "SECRET_KEY", "development-secret-key"
)

# MySQL connection configuration
database_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Improve database connection reliability
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_pre_ping": True,
    "pool_recycle": 280
}

# Initialize SQLAlchemy
db = SQLAlchemy(app)


# Student Database Model
class Student(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    course = db.Column(
        db.String(100),
        nullable=False
    )

    year = db.Column(
        db.String(30),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


# Create database tables when the application starts
with app.app_context():
    db.create_all()


# Home Page - Display Students
@app.route("/")
def index():

    search = request.args.get("q", "").strip()

    query = Student.query

    if search:
        query = query.filter(
            or_(
                Student.name.ilike(f"%{search}%"),
                Student.email.ilike(f"%{search}%")
            )
        )

    students = query.order_by(
        Student.id.desc()
    ).all()

    total_students = Student.query.count()

    return render_template(
        "index.html",
        students=students,
        total_students=total_students,
        search=search
    )


# Add Student
@app.route("/add", methods=["POST"])
def add_student():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    course = request.form.get("course", "").strip()
    year = request.form.get("year", "").strip()

    if not all([name, email, course, year]):
        flash("Please fill in all fields.", "danger")
        return redirect(url_for("index"))

    existing_student = Student.query.filter_by(
        email=email
    ).first()

    if existing_student:
        flash(
            "A student with this email already exists.",
            "warning"
        )
        return redirect(url_for("index"))

    student = Student(
        name=name,
        email=email,
        course=course,
        year=year
    )

    try:
        db.session.add(student)
        db.session.commit()

        flash(
            "Student added successfully!",
            "success"
        )

    except Exception:
        db.session.rollback()

        flash(
            "Unable to add student. Please try again.",
            "danger"
        )

    return redirect(url_for("index"))


# Delete Student
@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    student = db.session.get(Student, student_id)

    if student is None:
        flash("Student not found.", "danger")
        return redirect(url_for("index"))

    try:
        db.session.delete(student)
        db.session.commit()

        flash(
            "Student deleted successfully!",
            "success"
        )

    except Exception:
        db.session.rollback()

        flash(
            "Unable to delete student.",
            "danger"
        )

    return redirect(url_for("index"))


# Run Application
if __name__ == "__main__":
    app.run(
       host="0.0.0.0",
       port=5000,
       debug=False
    )
