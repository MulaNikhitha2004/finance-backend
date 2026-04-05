from flask import Flask
from database import db
from models import User, Finance
from auth import register_user, login_user
from finance import add_record
from flask_jwt_extended import JWTManager
from record_routes import record_bp

app = Flask(__name__)
app.register_blueprint(record_bp)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///finance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'super-secret-key'

db.init_app(app)
jwt = JWTManager(app)

@app.route('/')
def home():
    return "Finance Backend Running!"

@app.route('/register', methods=['POST'])
def register():
    return register_user()

@app.route('/login', methods=['POST'])
def login():
    return login_user()

@app.route('/add_record', methods=['POST'])
def add_finance():
    return add_record()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("Database created!")
    app.run(debug=True)