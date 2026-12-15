from flask import Flask, render_template, redirect, url_for, flash
from config import config
from models import db, User, Quiz, result
from forms import RegistrationForm, LoginForm, QuestionForm, QuizAnswerForm
from flask_bcrypt import Bcrypt
from flask_login import LoginManager, login_user, logout_user, login_required, current_user

app = Flask(__name__)
app.config.from_object(config)

bcrypt = Bcrypt(app)
db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.route('/')

def home():
    return render_template('index.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('home'))


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        email = form.email.data.lower().strip()
        username = form.username.data.strip()

        if User.query.filter_by(email=email).first():
            form.email.errors.append('Email already registered.')
            flash('This email is already registered.', 'danger')
            return render_template('register.html', form=form)

        new_user = User(
            username=username,
            email=email,
            password=bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        )
        db.session.add(new_user)
        db.session.commit()
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.lower().strip()).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user)
            flash(f'Welcome back, {user.username}!', 'success')
            return redirect(url_for('home'))
        form.password.errors.append('Invalid email or password.')
        flash('Invalid email or password.', 'danger')
    return render_template('login.html', form=form)


@app.route('/admin', methods=['GET', 'POST'])
def admin():
    form = QuestionForm()
    if form.validate_on_submit():
        question = Quiz(
            question_text=form.question_text.data.strip(),
            option1=form.option1.data.strip(),
            option2=form.option2.data.strip(),
            option3=form.option3.data.strip(),
            option4=form.option4.data.strip(),
            correct_option=form.correct_option.data.strip()
        )
        db.session.add(question)
        db.session.commit()
        flash('Question added successfully.', 'success')
        return redirect(url_for('admin'))
    return render_template('admin.html', form=form)


@app.route('/quiz', methods=['GET', 'POST'])
@login_required
def quiz():
    question = Quiz.query.order_by(Quiz.id.asc()).first()
    if question is None:
        return redirect(url_for('admin'))

    form = QuizAnswerForm()
    form.answer.choices = [
        (question.option1, question.option1),
        (question.option2, question.option2),
        (question.option3, question.option3),
        (question.option4, question.option4)
    ]

    if form.validate_on_submit():
        score = 1 if form.answer.data == question.correct_option else 0
        quiz_result = result(
            user_id=current_user.id,
            score=score,
            total_questions=1
        )
        db.session.add(quiz_result)
        db.session.commit()
        flash(f'Your answer was submitted. Score: {score}/1', 'success')
        return redirect(url_for('result_view'))

    return render_template('quiz.html', form=form, question=question.question_text)


@app.route('/result')
@login_required
def result_view():
    user_results = result.query.filter_by(user_id=current_user.id).order_by(result.id.desc()).all()
    latest = user_results[0] if user_results else None
    if latest:
        flash(f'Latest score: {latest.score}/{latest.total_questions}', 'info')
    return render_template('result.html', results=user_results, latest=latest)


with app.app_context():
    db.create_all()


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001, debug=True)