from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

#Setup
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)

#Row of Data
class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(128), nullable=False)
    completed = db.Column(db.Integer)
    created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"<Task {self.id}>"



#Routes to Website
@app.route("/")
def index():
    return render_template("index.html")



#Runner
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)