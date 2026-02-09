
from flask_jwt_extended import create_access_token,jwt_required
from flask import Blueprint, request, jsonify
from database import db,Student,User


student_routes = Blueprint("student_routes",__name__)

@student_routes.route("/register",methods=["POST"])
def register():
    data = request.json

    user = User(
        username=data["username"],
        password=data["password"]
    )
    db.session.add(user)
    db.session.commit()

    return jsonify({"message":"User registered successfully"}),201


@student_routes.route("/login",methods=["POST"])
def login():
    data = request.json
    user = User.query.filter_by(username=data["username"]).first()

    if not user or user.password != data["password"]:
        return jsonify({"message":"Invalid credentials"}),401
    
    token = create_access_token(identity=user.username)
    return jsonify(access_token=token)

#CREATE STUDENT
@student_routes.route("/students",methods=["POST"])
def add_student():
    data = request.json

    student = Student(
        name=data["name"],
        email=data["email"],
        age=data["age"],
        course=data["course"]
    )
    db.session.add(student)
    db.session.commit()

    return jsonify({"message":"Student added successfully"}),201


#GET ALL STUDENTS
@student_routes.route("/students",methods=["GET"])
@jwt_required()
def get_students():
    students = Student.query.order_by(Student.id.asc()).all()

    result =[]
    for s in students:
        result.append({
            "id": s.id,
            "name": s.name,
            "email": s.email,
            "age": s.age,
            "course": s.course

        })

    return jsonify(result),200    


#UPDATE STUDENT
@student_routes.route("/students/<int:id>",
                      methods=["PUT"])
def update_student(id):
    student = Student.query.get_or_404(id)
    data = request.json

    student.name = data.get("name",student.name)
    student.email = data.get("email",student.email)
    student.age = data.get("age",student.age)
    student.course = data.get("course",student.course)

    db.session.commit()
    return jsonify({"message":"Student updated successfully"}),200

#DELETE STUDENT
@student_routes.route("/students/<int:id>",methods=["DELETE"])
def delete_student(id):
    student = Student.query.get_or_404(id)

    db.session.delete(student)
    db.session.commit()

    return jsonify({"message":"Student deleted successfully"})