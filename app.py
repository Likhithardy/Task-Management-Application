from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SECRET_KEY'] = 'secret'

db = SQLAlchemy(app)

# Task Table
class Task(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    completed = db.Column(db.Boolean, default=False)

# Home Page
@app.route('/')
def index():

    tasks = Task.query.all()

    return render_template('index.html', tasks=tasks)

# Add Task
@app.route('/add', methods=['POST'])
def add():

    title = request.form['title']

    new_task = Task(title=title)

    db.session.add(new_task)

    db.session.commit()

    return redirect('/')

# Delete Task
@app.route('/delete/<int:id>')
def delete(id):

    task = Task.query.get(id)

    db.session.delete(task)

    db.session.commit()

    return redirect('/')

# Update Task
@app.route('/update/<int:id>')
def update(id):

    task = Task.query.get(id)

    task.completed = not task.completed

    db.session.commit()

    return redirect('/')

if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)