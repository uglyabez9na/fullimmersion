from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError
from app.models import User
from email_validator import *

class LoginForm(FlaskForm):
    username = StringField('Имя пользователя', validators=[DataRequired(message='Введите имя пользователя')])
    password = PasswordField('Пароль', validators=[DataRequired(message='Введите пароль')])
    remember_me = BooleanField('Запомнить меня')
    submit = SubmitField('Войти')

class RegistrationForm(FlaskForm):
    username = StringField('Имя пользователя', validators=[DataRequired(message='Введите логин')])
    email = StringField('Email', validators=[DataRequired(message='Введите email'), Email(message='Некорректный email')])
    password = PasswordField('Пароль', validators=[DataRequired(message='Введите пароль')])
    password2 = PasswordField('Повторите пароль', validators=[DataRequired(message='Повторите пароль'), EqualTo('password', message='Пароли должны совпадать')])
    submit = SubmitField('Зарегистрироваться')

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user is not None:
            raise ValidationError('Это имя пользователя уже занято')
    
    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError('Этот email уже зарегистрирован')