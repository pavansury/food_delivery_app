from .base import BaseModel, db

class Restaurant(BaseModel):
    __tablename__ = 'restaurants'
    
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    address = db.Column(db.Text, nullable=False)
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    image_url = db.Column(db.String(200))
    cuisine_type = db.Column(db.String(50))
    rating = db.Column(db.Float, default=0.0)
    delivery_time = db.Column(db.String(20))  # e.g., "30-45 mins"
    delivery_fee = db.Column(db.Float, default=0.0)
    minimum_order = db.Column(db.Float, default=0.0)
    is_active = db.Column(db.Boolean, default=True)
    
    # Relationships
    menu_items = db.relationship('MenuItem', backref='restaurant', lazy='dynamic')
    orders = db.relationship('Order', backref='restaurant', lazy='dynamic')
    
    def __repr__(self):
        return f'<Restaurant {self.name}>'