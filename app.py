from flask import Flask, render_template, redirect, url_for

from models import db, Todo

from forms import TodoForm


app = Flask(__name__)

# Configrations 

app.config['SECRET_KEY'] = "hfkajsfhkshfdks938298sgas"
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///todo.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create db if dosn't exist
with app.app_context():
    db.create_all()

@app.route('/', methods=["GET", "POST"])
def index():
    form = TodoForm()
    if form.validate_on_submit():
        new_task = Todo(task=form.task.data)
        db.session.add(new_task)
        db.session.commit()
        return redirect(url_for("index"))
    todos = Todo.query.order_by(Todo.created_at.desc()).all()
    return render_template("index.html", todos=todos, form=form)

    

@app.route('/delete/<int:id>')
def delete(id):
    task = Todo.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)