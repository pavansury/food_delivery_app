from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from flask_login import login_required, current_user
from models import db, Order, OrderItem, MenuItem, Restaurant, Payment, PaymentMethod, OrderStatus
from forms import CheckoutForm
from datetime import datetime, timedelta

orders_bp = Blueprint('orders', __name__)

@orders_bp.route('/cart')
def cart():
    cart_items = session.get('cart', {})
    cart_details = []
    total = 0
    
    for item_id, item_data in cart_items.items():
        menu_item = MenuItem.query.get(int(item_id))
        if menu_item:
            subtotal = menu_item.price * item_data['quantity']
            cart_details.append({
                'menu_item': menu_item,
                'quantity': item_data['quantity'],
                'special_instructions': item_data.get('special_instructions', ''),
                'subtotal': subtotal
            })
            total += subtotal
    
    return render_template('orders/cart.html', cart_items=cart_details, total=total)

@orders_bp.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    menu_item_id = request.form.get('menu_item_id')
    quantity = int(request.form.get('quantity', 1))
    special_instructions = request.form.get('special_instructions', '')
    
    menu_item = MenuItem.query.get_or_404(menu_item_id)
    
    if 'cart' not in session:
        session['cart'] = {}
    
    if menu_item_id in session['cart']:
        session['cart'][menu_item_id]['quantity'] += quantity
    else:
        session['cart'][menu_item_id] = {
            'quantity': quantity,
            'special_instructions': special_instructions
        }
    
    session.modified = True
    flash(f'{menu_item.name} added to cart!', 'success')
    
    return redirect(request.referrer or url_for('restaurants.list_restaurants'))

@orders_bp.route('/remove_from_cart/<int:item_id>')
def remove_from_cart(item_id):
    cart = session.get('cart', {})
    if str(item_id) in cart:
        del cart[str(item_id)]
        session['cart'] = cart
        session.modified = True
        flash('Item removed from cart', 'info')
    return redirect(url_for('orders.cart'))

@orders_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    cart_items = session.get('cart', {})
    if not cart_items:
        flash('Your cart is empty', 'warning')
        return redirect(url_for('restaurants.list_restaurants'))
    
    form = CheckoutForm()
    
    # Pre-fill form with user data
    if request.method == 'GET':
        form.delivery_address.data = current_user.address
        form.delivery_phone.data = current_user.phone
    
    if form.validate_on_submit():
        # Calculate totals
        subtotal = 0
        restaurant_id = None
        order_items_data = []
        
        for item_id, item_data in cart_items.items():
            menu_item = MenuItem.query.get(int(item_id))
            if menu_item:
                if restaurant_id is None:
                    restaurant_id = menu_item.restaurant_id
                elif restaurant_id != menu_item.restaurant_id:
                    flash('All items must be from the same restaurant', 'danger')
                    return redirect(url_for('orders.cart'))
                
                item_total = menu_item.price * item_data['quantity']
                subtotal += item_total
                
                order_items_data.append({
                    'menu_item_id': menu_item.id,
                    'quantity': item_data['quantity'],
                    'price': menu_item.price,
                    'special_instructions': item_data.get('special_instructions', '')
                })
        
        restaurant = Restaurant.query.get(restaurant_id)
        delivery_fee = restaurant.delivery_fee
        tax_amount = subtotal * 0.18  # 18% tax
        total_amount = subtotal + delivery_fee + tax_amount
        
        # Create order
        order = Order(
            user_id=current_user.id,
            restaurant_id=restaurant_id,
            total_amount=total_amount,
            delivery_fee=delivery_fee,
            tax_amount=tax_amount,
            delivery_address=form.delivery_address.data,
            delivery_phone=form.delivery_phone.data,
            special_instructions=form.special_instructions.data,
            estimated_delivery_time=datetime.utcnow() + timedelta(minutes=45)
        )
        
        db.session.add(order)
        db.session.flush()  # To get order ID
        
        # Create order items
        for item_data in order_items_data:
            order_item = OrderItem(**item_data, order_id=order.id)
            db.session.add(order_item)
        
        # Create payment record
        payment = Payment(
            order_id=order.id,
            amount=total_amount,
            payment_method=PaymentMethod(form.payment_method.data)
        )
        db.session.add(payment)
        
        db.session.commit()
        
        # Clear cart
        session.pop('cart', None)
        
        flash('Order placed successfully!', 'success')
        return redirect(url_for('orders.order_detail', order_id=order.id))
    
    # Calculate cart summary for display
    cart_summary = {
        'items': [],
        'subtotal': 0,
        'delivery_fee': 0,
        'tax_amount': 0,
        'total': 0
    }
    
    restaurant = None
    for item_id, item_data in cart_items.items():
        menu_item = MenuItem.query.get(int(item_id))
        if menu_item:
            if restaurant is None:
                restaurant = menu_item.restaurant
            
            subtotal = menu_item.price * item_data['quantity']
            cart_summary['items'].append({
                'menu_item': menu_item,
                'quantity': item_data['quantity'],
                'subtotal': subtotal
            })
            cart_summary['subtotal'] += subtotal
    
    if restaurant:
        cart_summary['delivery_fee'] = restaurant.delivery_fee
        cart_summary['tax_amount'] = cart_summary['subtotal'] * 0.18
        cart_summary['total'] = (cart_summary['subtotal'] + 
                                cart_summary['delivery_fee'] + 
                                cart_summary['tax_amount'])
    
    return render_template('checkout.html', form=form, cart_summary=cart_summary, restaurant=restaurant)

@orders_bp.route('/orders')
@login_required
def user_orders():
    page = request.args.get('page', 1, type=int)
    orders = Order.query.filter_by(user_id=current_user.id)\
                       .order_by(Order.created_at.desc())\
                       .paginate(page=page, per_page=10, error_out=False)
    return render_template('orders.html', orders=orders)

@orders_bp.route('/order/<int:order_id>')
@login_required
def order_detail(order_id):
    order = Order.query.get_or_404(order_id)
    if order.user_id != current_user.id:
        flash('Access denied', 'danger')
        return redirect(url_for('orders.user_orders'))
    return render_template('order_detail.html', order=order)