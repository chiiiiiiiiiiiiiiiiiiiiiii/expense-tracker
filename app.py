from flask import Flask
from routes.user_routes import user_bp 
from routes.expense_routes import expense_bp 
from flask_cors import CORS
app = Flask(__name__)

CORS(app)
app.register_blueprint(user_bp)
app.register_blueprint(expense_bp)


if __name__ == "__main__":
    app.run()