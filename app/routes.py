from flask import render_template, flash, redirect, url_for
from app import app
from app.forms import LoginForm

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
        flash(f'Запрошен вход для пользователя {form.username.data}, запомнить={form.remember_me.data}')
        return redirect(url_for('index'))
    return render_template('login.html', title='Авторизация', form=form)