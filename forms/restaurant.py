from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, FloatField, SelectField, BooleanField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange, Optional

class RestaurantForm(FlaskForm):
    name = StringField('Restaurant Name', validators=[DataRequired(), Length(min=2, max=120)])
    description = TextAreaField('Description', validators=[Length(max=500)])
    address = TextAreaField('Address', validators=[DataRequired(), Length(max=500)])
    phone = StringField('Phone Number', validators=[DataRequired(), Length(min=10, max=15)])
    email = StringField('Email', validators=[Optional(), Length(max=120)])
    cuisine_type = SelectField('Cuisine Type', choices=[
        ('indian', 'Indian'),
        ('chinese', 'Chinese'),
        ('italian', 'Italian'),
        ('mexican', 'Mexican'),
        ('thai', 'Thai'),
        ('american', 'American'),
        ('mediterranean', 'Mediterranean'),
        ('japanese', 'Japanese'),
        ('fast_food', 'Fast Food'),
        ('other', 'Other')
    ], validators=[DataRequired()])
    delivery_time = StringField('Delivery Time (e.g., 30-45 mins)', validators=[DataRequired()])
    delivery_fee = FloatField('Delivery Fee', validators=[NumberRange(min=0)])
    minimum_order = FloatField('Minimum Order Amount', validators=[NumberRange(min=0)])
    image = FileField('Restaurant Image', validators=[FileAllowed(['jpg', 'png', 'jpeg'], 'Images only!')])
    is_active = BooleanField('Active')
    submit = SubmitField('Save Restaurant')

class MenuItemForm(FlaskForm):
    name = StringField('Item Name', validators=[DataRequired(), Length(min=2, max=120)])
    description = TextAreaField('Description', validators=[Length(max=500)])
    price = FloatField('Price', validators=[DataRequired(), NumberRange(min=0.01)])
    category = SelectField('Category', choices=[
        ('appetizers', 'Appetizers'),
        ('main_course', 'Main Course'),
        ('desserts', 'Desserts'),
        ('beverages', 'Beverages'),
        ('snacks', 'Snacks'),
        ('soups', 'Soups'),
        ('salads', 'Salads'),
        ('other', 'Other')
    ], validators=[DataRequired()])
    preparation_time = IntegerField('Preparation Time (minutes)', validators=[NumberRange(min=1, max=180)])
    is_vegetarian = BooleanField('Vegetarian')
    is_vegan = BooleanField('Vegan')
    is_available = BooleanField('Available')
    image = FileField('Item Image', validators=[FileAllowed(['jpg', 'png', 'jpeg'], 'Images only!')])
    submit = SubmitField('Save Menu Item')