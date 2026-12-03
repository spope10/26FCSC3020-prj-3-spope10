# SecureTrack - Registration and login forms
# Author: Soni Pope

from flask_wtf import FlaskForm
from wtforms import TextAreaField, SelectField
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import (
    DataRequired, Email, Length, EqualTo
)


class RegistrationForm(FlaskForm):
    name = StringField(
        "Name", validators=[DataRequired(), Length(max=100)]
    )
    email = StringField(
        "Email",
        validators=[DataRequired(), Email(), Length(max=255)]
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=8, max=128)]
    )
    confirm_password = PasswordField(
        "Confirm Password",
        validators=[DataRequired(), EqualTo("password")]
    )
    submit = SubmitField("Register")


class LoginForm(FlaskForm):
    email = StringField(
        "Email",
        validators=[DataRequired(), Email(), Length(max=255)]
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(max=128)]
    )
    submit = SubmitField("Login")


class LogoutForm(FlaskForm):
    submit = SubmitField("Logout")


class IncidentForm(FlaskForm):
    title = StringField(
        "Title",
        validators=[DataRequired(), Length(max=150)]
    )
    description = TextAreaField(
        "Description", validators=[DataRequired()]
    )
    severity = SelectField(
        "Severity",
        choices=["Low", "Medium", "High", "Critical"]
    )
    status = SelectField(
        "Status",
        choices=["Open", "In Progress", "Resolved"]
    )
    submit = SubmitField("Save")


class DeleteForm(FlaskForm):
    submit = SubmitField("Delete")
