from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from functools import wraps
from datetime import datetime
from models import db, User, Restaurant, MenuItem, Order, OrderStatus
from forms import RestaurantForm, MenuItemForm
from services.file_upload_service import save_uploaded_file

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('admin_logged_in'):
            flash('Admin access required', 'danger')
            return redirect(url_for('auth.admin_login'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/')
@admin_required
def dashboard():
    # Get statistics
    stats = {
        'total_users': User.query.count(),
        'total_restaurants': Restaurant.query.count(),
        'total_orders': Order.query.count(),
        'pending_orders': Order.query.filter_by(status=OrderStatus.PENDING).count(),
        'revenue': db.session.query(db.func.sum(Order.total_amount)).scalar() or 0
    }
    
    # Recent orders
    recent_orders = Order.query.order_by(Order.created_at.desc()).limit(10).all()
    
    return render_template('admin/dashboard.html', stats=stats, recent_orders=recent_orders)

@admin_bp.route('/restaurants')
@admin_required
def restaurants():
    page = request.args.get('page', 1, type=int)
    restaurants = Restaurant.query.paginate(
        page=page, per_page=20, error_out=False
    )
    return render_template('admin/restaurants.html', restaurants=restaurants)

@admin_bp.route('/restaurants/add', methods=['GET', 'POST'])
@admin_required
def add_restaurant():
    form = RestaurantForm()
    if form.validate_on_submit():
        restaurant = Restaurant(
            name=form.name.data,
            description=form.description.data,
            address=form.address.data,
            phone=form.phone.data,
            email=form.email.data,
            cuisine_type=form.cuisine_type.data,
            delivery_time=form.delivery_time.data,
            delivery_fee=form.delivery_fee.data,
            minimum_order=form.minimum_order.data,
            is_active=form.is_active.data
        )
        
        if form.image.data:
            filename = save_uploaded_file(form.image.data, 'restaurants')
            restaurant.image_url = f'/static/uploads/restaurants/{filename}'
        
        db.session.add(restaurant)
        db.session.commit()
        flash('Restaurant added successfully!', 'success')
        return redirect(url_for('admin.restaurants'))
    
    return render_template('admin/restaurant_form.html', form=form, title='Add Restaurant')

@admin_bp.route('/restaurants/<int:restaurant_id>/edit', methods=['GET', 'POST'])
@admin_required
def edit_restaurant(restaurant_id):
    restaurant = Restaurant.query.get_or_404(restaurant_id)
    form = RestaurantForm(obj=restaurant)
    
    if form.validate_on_submit():
        form.populate_obj(restaurant)
        
        if form.image.data:
            filename = save_uploaded_file(form.image.data, 'restaurants')
            restaurant.image_url = f'/static/uploads/restaurants/{filename}'
        
        db.session.commit()
        flash('Restaurant updated successfully!', 'success')
        return redirect(url_for('admin.restaurants'))
    
    return render_template('admin/restaurant_form.html', form=form, restaurant=restaurant, title='Edit Restaurant')

@admin_bp.route('/restaurants/<int:restaurant_id>/menu')
@admin_required
def restaurant_menu(restaurant_id):
    restaurant = Restaurant.query.get_or_404(restaurant_id)
    page = request.args.get('page', 1, type=int)
    menu_items = MenuItem.query.filter_by(restaurant_id=restaurant_id).paginate(
        page=page, per_page=20, error_out=False
    )
    return render_template('admin/menu_items.html', restaurant=restaurant, menu_items=menu_items)

@admin_bp.route('/restaurants/<int:restaurant_id>/menu/add', methods=['GET', 'POST'])
@admin_required
def add_menu_item(restaurant_id):
    restaurant = Restaurant.query.get_or_404(restaurant_id)
    form = MenuItemForm()
    
    if form.validate_on_submit():
        menu_item = MenuItem(
            restaurant_id=restaurant_id,
            name=form.name.data,
            description=form.description.data,
            price=form.price.data,
            category=form.category.data,
            preparation_time=form.preparation_time.data,
            is_vegetarian=form.is_vegetarian.data,
            is_vegan=form.is_vegan.data,
            is_available=form.is_available.data
        )
        
        if form.image.data:
            filename = save_uploaded_file(form.image.data, 'menu_items')
            menu_item.image_url = f'/static/uploads/menu_items/{filename}'
        
        db.session.add(menu_item)
        db.session.commit()
        flash('Menu item added successfully!', 'success')
        return redirect(url_for('admin.restaurant_menu', restaurant_id=restaurant_id))
    
    return render_template('admin/menu_item_form.html', form=form, restaurant=restaurant, title='Add Menu Item')

@admin_bp.route('/orders')
@admin_required
def orders():
    page = request.args.get('page', 1, type=int)
    status_filter = request.args.get('status', '')
    
    query = Order.query
    if status_filter:
        query = query.filter_by(status=OrderStatus(status_filter))
    
    orders = query.order_by(Order.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    
    return render_template('admin/orders.html', orders=orders, status_filter=status_filter)

@admin_bp.route('/orders/<int:order_id>/update_status', methods=['POST'])
@admin_required
def update_order_status(order_id):
    order = Order.query.get_or_404(order_id)
    new_status = request.form.get('status')
    
    if new_status in [status.value for status in OrderStatus]:
        order.status = OrderStatus(new_status)
        if new_status == 'delivered':
            order.delivered_at = datetime.utcnow()
        db.session.commit()
        flash('Order status updated successfully!', 'success')
    else:
        flash('Invalid status', 'danger')
    
    return redirect(url_for('admin.orders'))

@admin_bp.route('/users')
@admin_required
def users():
    page = request.args.get('page', 1, type=int)
    users = User.query.paginate(
        page=page, per_page=20, error_out=False
    )
    return render_template('admin/users.html', users=users)