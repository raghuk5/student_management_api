from flask import Flask
import config
from database import db
from routes import student_routes
from flask_jwt_extended import JWTManager

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] =  config.SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = config.SQLALCHEMY_TRACK_MODIFICATIONS
app.config["JWT_SECRET_KEY"] = "super-secret-key"

db.init_app(app)
jwt = JWTManager(app)
app.register_blueprint(student_routes)



@app.route("/")
def home():
    return {"message":"Student API is running"} 

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)    