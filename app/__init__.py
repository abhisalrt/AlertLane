from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    from .routes import main, simulate_traffic_data
    app.register_blueprint(main)

    with app.app_context():
        db.create_all()

    import threading

    def run_simulation():
        with app.app_context():
            simulate_traffic_data()

    thread = threading.Thread(target=run_simulation)
    thread.daemon = True
    thread.start()

    return app
