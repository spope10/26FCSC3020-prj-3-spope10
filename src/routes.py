# SecureTrack - Application routes
# Author: Soni Pope

from flask import (
    Blueprint, render_template, redirect, url_for, flash, abort
)
from flask_login import (
    login_user, logout_user, login_required, current_user
)
from sqlalchemy.exc import IntegrityError

from src.app import db
from src.models import User
from src.forms import RegistrationForm, LoginForm, LogoutForm


main = Blueprint("main", __name__)


@main.app_context_processor
def inject_logout_form():
    return {"logout_form": LogoutForm()}


@main.route("/")
def index():
    return render_template("index.html")


@main.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = RegistrationForm()

    if form.validate_on_submit():
        email = form.email.data.strip().lower()

        if User.query.filter_by(email=email).first():
            flash("Email already registered.", "danger")
        else:
            user = User(
                name=form.name.data.strip(),
                email=email
            )
            user.set_password(form.password.data)

            try:
                db.session.add(user)
                db.session.commit()
            except IntegrityError:
                db.session.rollback()
                flash("Unable to register this account.", "danger")
            else:
                flash("Registration successful. Please log in.", "success")
                return redirect(url_for("main.login"))

    return render_template("register.html", form=form)


@main.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = LoginForm()

    if form.validate_on_submit():
        email = form.email.data.strip().lower()
        user = User.query.filter_by(email=email).first()

        if user and user.check_password(form.password.data):
            login_user(user)
            flash("Login successful.", "success")
            return redirect(url_for("main.index"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html", form=form)


@main.route("/logout", methods=["POST"])
@login_required
def logout():
    if not LogoutForm().validate_on_submit():
        abort(400)

    logout_user()
    flash("You have been logged out.", "success")
    return redirect(url_for("main.index"))
