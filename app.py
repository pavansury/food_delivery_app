from flask import Flask, render_template, request, session
from flask_login import LoginManager, current_user
from config import Config
from models import db, User, Restaurant, MenuItem
from routes import auth_bp, restaurants_bp, orders_bp, admin_bp
from services.cart_service import CartService

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize extensions
    db.init_app(app)
    
    # Setup Flask-Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(restaurants_bp)
    app.register_blueprint(orders_bp)
    app.register_blueprint(admin_bp)
    
    # Main routes
    @app.route('/')
    def index():
        # Featured restaurants
        featured_restaurants = Restaurant.query.filter_by(is_active=True).limit(6).all()
        
        # Popular cuisines
        cuisines = [
            {'name': 'Indian', 'value': 'indian', 'icon': '🍛'},
            {'name': 'Chinese', 'value': 'chinese', 'icon': '🥢'},
            {'name': 'Italian', 'value': 'italian', 'icon': '🍝'},
            {'name': 'Mexican', 'value': 'mexican', 'icon': '🌮'},
            {'name': 'Thai', 'value': 'thai', 'icon': '🍜'},
            {'name': 'Fast Food', 'value': 'fast_food', 'icon': '🍔'}
        ]
        
        return render_template('main/index.html', 
                             restaurants=featured_restaurants, 
                             cuisines=cuisines)
    
    # Template context processors
    @app.context_processor
    def inject_cart_info():
        cart_count = 0
        if 'cart' in session:
            cart_count = CartService.get_cart_count()
        return {'cart_count': cart_count}
    
    # Error handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('errors/500.html'), 500
    
    # Create tables
    with app.app_context():
        db.create_all()
        
        # Create admin user if it doesn't exist
        admin_user = User.query.filter_by(username=Config.ADMIN_USERNAME).first()
        if not admin_user:
            admin_user = User(
                username=Config.ADMIN_USERNAME,
                email='admin@fooddelivery.com',
                full_name='Admin User',
                phone='1234567890',
                address='Admin Address',
                is_admin=True
            )
            admin_user.set_password(Config.ADMIN_PASSWORD)
            db.session.add(admin_user)
            db.session.commit()
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)