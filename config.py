import os
class config:
    SECRET_KEY="mysecretkey123"
    BASE_DIR=os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI='sqlite:///' + os.path.join(BASE_DIR, 'quizapp.db')
    SQLALCHEMY_TRACK_MODIFICATIONS=False