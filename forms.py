


from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length

class TodoForm(FlaskForm):

    task = StringField("Task", validators=[
        DataRequired(), Length(min=10, max=380)], 
        render_kw={"class": "form-control", "placeholder": "Enter a task"})
    

    submit = SubmitField("Add Task", render_kw={"class": "btn btn-primary"})