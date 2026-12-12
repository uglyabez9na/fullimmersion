from flask import render_template, flash, redirect, url_for
from app import app, db
from app.forms import LoginForm, RegistrationForm
from app.models import User

@app.route('/')
@app.route('/index')
def index():
    user = {'username': 'Иван'}
    featured = {
        'title': 'Интерстеллар',
        'year': 2014,
        'genre': 'Фантастика, драма',
        'rating': '8.7',
        'description': 'Путешествие группы исследователей за пределы нашей галактики сквозь червоточину в поисках нового дома для человечества.'
    }
    catalog = [
        {
            'title': 'Декстер',
            'type': 'Сериал',
            'year': 2006,
            'rating': '8.7',
            'poster': '/static/images/images2.jfif'
        },
        {
            'title': 'Семь',
            'type': 'Фильм',
            'year': 1995,
            'rating': '8.6',
            'poster': '/static/images/images 3.jfif'
        },
        {
            'title': 'Менталист',
            'type': 'Сериал',
            'year': 2008,
            'rating': '8.2',
            'poster': '/static/images/images (4).jfif'
        },
        {
            'title': 'Начало',
            'type': 'Фильм',
            'year': 2010,
            'rating': '8.8',
            'poster': '/static/images/images (3).jfif'
        }
    ]
    return render_template('index.html', title='Главная', user=user, featured=featured, catalog=catalog)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('Неверное имя пользователя или пароль')
            return redirect(url_for('login'))
        flash(f'Вход выполнен для пользователя {user.username} (запомнить={form.remember_me.data})')
        return redirect(url_for('index'))
    return render_template('login.html', title='Авторизация', form=form)

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Поздравляем, вы успешно зарегистрированы! Теперь можете войти.')
        return redirect(url_for('login'))
    return render_template('register.html', title='Регистрация', form=form)