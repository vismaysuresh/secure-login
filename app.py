from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from email_validator import validate_email, EmailNotValidError

from config import Config
from models import db, User

app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
bcrypt = Bcrypt(app)
jwt = JWTManager(app)

limiter = Limiter(
    key_func=get_remote_address,
    app=app,
    default_limits=["200 per day"]
)

with app.app_context():
    db.create_all()

# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        role = request.form["role"]

        try:
            validate_email(email)
        except EmailNotValidError:
            return "Invalid email", 400

        if len(password) < 8:
            return "Password too weak", 400

        if User.query.filter_by(email=email).first():
            return "User already exists", 409

        hashed = bcrypt.generate_password_hash(password).decode("utf-8")

        user = User(
            username=username,
            email=email,
            password=hashed,
            role=role,
            failed_attempts=0,
            locked=False
        )

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
@limiter.limit("5 per minute")
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if not user:
            return "Invalid credentials", 401

        if user.locked:
            return "Account locked due to multiple failed attempts", 403

        if bcrypt.check_password_hash(user.password, password):
            user.failed_attempts = 0
            db.session.commit()

            access_token = create_access_token(
                identity={"id": user.id, "role": user.role}
            )

            return jsonify(access_token=access_token)

        # Failed login
        user.failed_attempts += 1
        if user.failed_attempts >= 5:
            user.locked = True

        db.session.commit()
        return "Invalid credentials", 401

    return render_template("login.html")

# ---------------- ADMIN ----------------
@app.route("/admin")
@jwt_required()
def admin():
    identity = get_jwt_identity()

    if identity["role"] != "Admin":
        return "Access Denied", 403

    users = User.query.all()
    return render_template("admin.html", users=users)

# ---------------- USER ----------------
@app.route("/user")
@jwt_required()
def user_dashboard():
    identity = get_jwt_identity()
    return render_template("user.html", user=identity)

if __name__ == "__main__":
    app.run(debug=True)
