from .auth import auth_bp
from .restaurants import restaurants_bp
from .orders import orders_bp
from .admin.dashboard import admin_bp

__all__ = ['auth_bp', 'restaurants_bp', 'orders_bp', 'admin_bp']