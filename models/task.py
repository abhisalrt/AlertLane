from app import db

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    priority = db.Column(db.Integer, nullable=False)
    task = db.Column(db.String(200), nullable=False)
