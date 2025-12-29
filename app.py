from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# CONFIGURATION
# This tells Flask to create a database file named 'todo.db' in your project folder
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
# This suppresses a warning message
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the database
db = SQLAlchemy(app)

# DATABASE MODEL
# This class defines the structure of our table in the database
class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)      # Unique ID for each task
    title = db.Column(db.String(100), nullable=False) # The task text
    complete = db.Column(db.Boolean, default=False)   # Is it done? (True/False)

# ROUTES
@app.route('/')
def index():
    # Query the database to get all tasks
    todo_list = Todo.query.all()
    return render_template('index.html', todo_list=todo_list)

@app.route('/add', methods=['POST'])
def add():
    # Get the task title from the form
    title = request.form.get('title')
    # Create a new Todo object
    new_todo = Todo(title=title, complete=False)
    # Add it to the database session and commit (save) it
    db.session.add(new_todo)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/update/<int:todo_id>')
def update(todo_id):
    # Find the specific task by its ID
    todo = Todo.query.get_or_404(todo_id)
    # Flip the status (if incomplete, make complete; if complete, make incomplete)
    todo.complete = not todo.complete
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:todo_id>')
def delete(todo_id):
    # Find the task and delete it
    todo = Todo.query.get_or_404(todo_id)
    db.session.delete(todo)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    # This creates the database file (todo.db) if it doesn't exist yet
    with app.app_context():
        db.create_all()
        
    app.run(debug=True, port=5000)