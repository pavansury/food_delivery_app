from flask import session
from models import MenuItem

class CartService:
    @staticmethod
    def add_item(menu_item_id, quantity=1, special_instructions=''):
        """Add item to cart"""
        if 'cart' not in session:
            session['cart'] = {}
        
        cart = session['cart']
        item_id = str(menu_item_id)
        
        if item_id in cart:
            cart[item_id]['quantity'] += quantity
        else:
            cart[item_id] = {
                'quantity': quantity,
                'special_instructions': special_instructions
            }
        
        session['cart'] = cart
        session.modified = True
    
    @staticmethod
    def remove_item(menu_item_id):
        """Remove item from cart"""
        cart = session.get('cart', {})
        item_id = str(menu_item_id)
        
        if item_id in cart:
            del cart[item_id]
            session['cart'] = cart
            session.modified = True
    
    @staticmethod
    def update_quantity(menu_item_id, quantity):
        """Update item quantity in cart"""
        cart = session.get('cart', {})
        item_id = str(menu_item_id)
        
        if item_id in cart and quantity > 0:
            cart[item_id]['quantity'] = quantity
            session['cart'] = cart
            session.modified = True
        elif item_id in cart and quantity <= 0:
            CartService.remove_item(menu_item_id)
    
    @staticmethod
    def get_cart_items():
        """Get cart items with details"""
        cart = session.get('cart', {})
        items = []
        
        for item_id, item_data in cart.items():
            menu_item = MenuItem.query.get(int(item_id))
            if menu_item:
                items.append({
                    'menu_item': menu_item,
                    'quantity': item_data['quantity'],
                    'special_instructions': item_data.get('special_instructions', ''),
                    'subtotal': menu_item.price * item_data['quantity']
                })
        
        return items
    
    @staticmethod
    def get_cart_total():
        """Calculate total cart amount"""
        items = CartService.get_cart_items()
        return sum(item['subtotal'] for item in items)
    
    @staticmethod
    def get_cart_count():
        """Get total number of items in cart"""
        cart = session.get('cart', {})
        return sum(item['quantity'] for item in cart.values())
    
    @staticmethod
    def clear_cart():
        """Clear all items from cart"""
        session.pop('cart', None)
        session.modified = True