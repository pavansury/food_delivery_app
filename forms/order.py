from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, IntegerField, SubmitField, HiddenField
from wtforms.validators import DataRequired, Length, NumberRange

class CheckoutForm(FlaskForm):
    delivery_address = TextAreaField('Delivery Address', validators=[DataRequired(), Length(max=500)])
    delivery_phone = StringField('Phone Number', validators=[DataRequired(), Length(min=10, max=15)])
    payment_method = SelectField('Payment Method', choices=[
        ('cash_on_delivery', 'Cash on Delivery'),
        ('credit_card', 'Credit Card'),
        ('debit_card', 'Debit Card'),
        ('upi', 'UPI'),
        ('wallet', 'Wallet')
    ], validators=[DataRequired()])
    special_instructions = TextAreaField('Special Instructions', validators=[Length(max=500)])
    submit = SubmitField('Place Order')

class AddToCartForm(FlaskForm):
    menu_item_id = HiddenField('Menu Item ID', validators=[DataRequired()])
    quantity = IntegerField('Quantity', validators=[DataRequired(), NumberRange(min=1, max=10)], default=1)
    special_instructions = TextAreaField('Special Instructions', validators=[Length(max=200)])
    submit = SubmitField('Add to Cart')