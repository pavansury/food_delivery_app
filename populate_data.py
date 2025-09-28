from app import create_app
from models import db, User, Restaurant, MenuItem, OrderStatus, PaymentMethod
from werkzeug.security import generate_password_hash

def populate_sample_data():
    app = create_app()
    
    with app.app_context():
        # Clear existing data (except admin user)
        MenuItem.query.delete()
        Restaurant.query.delete()
        
        # Create sample restaurants
        restaurants = [
            {
                'name': 'Spice Garden',
                'description': 'Authentic Indian cuisine with traditional flavors and modern presentation.',
                'address': '123 Main Street, Food District, City',
                'phone': '9876543210',
                'email': 'contact@spicegarden.com',
                'cuisine_type': 'indian',
                'rating': 4.5,
                'delivery_time': '30-40 mins',
                'delivery_fee': 30.0,
                'minimum_order': 200.0,
                'is_active': True,
                'image_url': 'https://images.unsplash.com/photo-1565557623262-b51c2513a641?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Dragon Palace',
                'description': 'Delicious Chinese food with fresh ingredients and authentic recipes.',
                'address': '456 Food Street, China Town, City',
                'phone': '9876543211',
                'email': 'info@dragonpalace.com',
                'cuisine_type': 'chinese',
                'rating': 4.3,
                'delivery_time': '25-35 mins',
                'delivery_fee': 25.0,
                'minimum_order': 150.0,
                'is_active': True,
                'image_url': 'https://images.unsplash.com/photo-1526318472351-c75fcf070305?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Pizza Corner',
                'description': 'Wood-fired pizzas with fresh toppings and crispy crusts.',
                'address': '789 Pizza Lane, Italian Quarter, City',
                'phone': '9876543212',
                'email': 'hello@pizzacorner.com',
                'cuisine_type': 'italian',
                'rating': 4.7,
                'delivery_time': '20-30 mins',
                'delivery_fee': 20.0,
                'minimum_order': 180.0,
                'is_active': True,
                'image_url': 'https://images.unsplash.com/photo-1565299624946-b28f40a0ca4b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Taco Fiesta',
                'description': 'Fresh Mexican flavors with authentic spices and vibrant ingredients.',
                'address': '321 Taco Street, Mexican Plaza, City',
                'phone': '9876543213',
                'email': 'orders@tacofiesta.com',
                'cuisine_type': 'mexican',
                'rating': 4.4,
                'delivery_time': '25-35 mins',
                'delivery_fee': 35.0,
                'minimum_order': 170.0,
                'is_active': True,
                'image_url': 'https://images.unsplash.com/photo-1565299507177-b0ac66763828?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Burger Junction',
                'description': 'Juicy burgers, crispy fries, and milkshakes made with premium ingredients.',
                'address': '654 Burger Boulevard, Fast Food District, City',
                'phone': '9876543214',
                'email': 'contact@burgerjunction.com',
                'cuisine_type': 'fast_food',
                'rating': 4.2,
                'delivery_time': '15-25 mins',
                'delivery_fee': 15.0,
                'minimum_order': 120.0,
                'is_active': True,
                'image_url': 'https://images.unsplash.com/photo-1571091718767-18b5b1457add?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Thai Orchid',
                'description': 'Authentic Thai cuisine with perfect balance of sweet, sour, and spicy flavors.',
                'address': '987 Thai Avenue, Asian District, City',
                'phone': '9876543215',
                'email': 'info@thaiorchid.com',
                'cuisine_type': 'thai',
                'rating': 4.6,
                'delivery_time': '35-45 mins',
                'delivery_fee': 40.0,
                'minimum_order': 220.0,
                'is_active': True,
                'image_url': 'https://images.unsplash.com/photo-1559847844-d721426d6edc?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80'
            }
        ]
        
        for restaurant_data in restaurants:
            restaurant = Restaurant(**restaurant_data)
            db.session.add(restaurant)
            db.session.flush()  # Get restaurant ID
            
            # Add menu items for each restaurant
            if restaurant.cuisine_type == 'indian':
                menu_items = [
                    {'name': 'Butter Chicken', 'description': 'Creamy tomato-based curry with tender chicken pieces', 'price': 280, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 20},
                    {'name': 'Paneer Makhani', 'description': 'Rich cottage cheese curry in buttery tomato sauce', 'price': 250, 'category': 'main_course', 'is_vegetarian': True, 'preparation_time': 15},
                    {'name': 'Biryani (Chicken)', 'description': 'Fragrant basmati rice with spiced chicken', 'price': 320, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 25},
                    {'name': 'Dal Tadka', 'description': 'Tempered yellow lentils with aromatic spices', 'price': 180, 'category': 'main_course', 'is_vegetarian': True, 'preparation_time': 12},
                    {'name': 'Samosa (2 pcs)', 'description': 'Crispy pastries filled with spiced potatoes', 'price': 60, 'category': 'appetizers', 'is_vegetarian': True, 'preparation_time': 8},
                    {'name': 'Gulab Jamun (2 pcs)', 'description': 'Sweet milk dumplings in sugar syrup', 'price': 80, 'category': 'desserts', 'is_vegetarian': True, 'preparation_time': 5},
                ]
            elif restaurant.cuisine_type == 'chinese':
                menu_items = [
                    {'name': 'Kung Pao Chicken', 'description': 'Spicy stir-fried chicken with peanuts and vegetables', 'price': 260, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 18},
                    {'name': 'Vegetable Fried Rice', 'description': 'Wok-fried rice with mixed vegetables and soy sauce', 'price': 180, 'category': 'main_course', 'is_vegetarian': True, 'preparation_time': 12},
                    {'name': 'Sweet & Sour Pork', 'description': 'Battered pork with bell peppers in tangy sauce', 'price': 290, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 20},
                    {'name': 'Spring Rolls (4 pcs)', 'description': 'Crispy rolls filled with vegetables', 'price': 120, 'category': 'appetizers', 'is_vegetarian': True, 'preparation_time': 10},
                    {'name': 'Manchow Soup', 'description': 'Spicy vegetable soup with crispy noodles', 'price': 90, 'category': 'soups', 'is_vegetarian': True, 'preparation_time': 8},
                    {'name': 'Honey Chili Cauliflower', 'description': 'Crispy cauliflower in sweet and spicy sauce', 'price': 200, 'category': 'appetizers', 'is_vegetarian': True, 'preparation_time': 15},
                ]
            elif restaurant.cuisine_type == 'italian':
                menu_items = [
                    {'name': 'Margherita Pizza', 'description': 'Classic pizza with tomato sauce, mozzarella, and basil', 'price': 320, 'category': 'main_course', 'is_vegetarian': True, 'preparation_time': 15},
                    {'name': 'Pepperoni Pizza', 'description': 'Spicy pepperoni with mozzarella on tomato base', 'price': 380, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 15},
                    {'name': 'Pasta Carbonara', 'description': 'Creamy pasta with bacon, eggs, and parmesan', 'price': 300, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 18},
                    {'name': 'Chicken Alfredo Pasta', 'description': 'Grilled chicken with fettuccine in white sauce', 'price': 350, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 20},
                    {'name': 'Garlic Bread', 'description': 'Toasted bread with garlic butter and herbs', 'price': 120, 'category': 'appetizers', 'is_vegetarian': True, 'preparation_time': 8},
                    {'name': 'Tiramisu', 'description': 'Classic Italian dessert with coffee and mascarpone', 'price': 180, 'category': 'desserts', 'is_vegetarian': True, 'preparation_time': 5},
                ]
            elif restaurant.cuisine_type == 'mexican':
                menu_items = [
                    {'name': 'Chicken Tacos (3 pcs)', 'description': 'Soft tacos with grilled chicken, salsa, and vegetables', 'price': 280, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 12},
                    {'name': 'Veggie Burrito', 'description': 'Large tortilla filled with beans, rice, and vegetables', 'price': 250, 'category': 'main_course', 'is_vegetarian': True, 'preparation_time': 10},
                    {'name': 'Beef Quesadilla', 'description': 'Grilled tortilla with beef and melted cheese', 'price': 320, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 15},
                    {'name': 'Guacamole & Chips', 'description': 'Fresh avocado dip with crispy tortilla chips', 'price': 150, 'category': 'appetizers', 'is_vegetarian': True, 'preparation_time': 5},
                    {'name': 'Mexican Rice Bowl', 'description': 'Cilantro lime rice with beans and toppings', 'price': 220, 'category': 'main_course', 'is_vegetarian': True, 'preparation_time': 8},
                    {'name': 'Churros (4 pcs)', 'description': 'Fried dough pastry with cinnamon sugar', 'price': 120, 'category': 'desserts', 'is_vegetarian': True, 'preparation_time': 10},
                ]
            elif restaurant.cuisine_type == 'fast_food':
                menu_items = [
                    {'name': 'Classic Beef Burger', 'description': 'Juicy beef patty with lettuce, tomato, and special sauce', 'price': 180, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 8},
                    {'name': 'Chicken Burger', 'description': 'Crispy chicken breast with mayo and pickles', 'price': 160, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 8},
                    {'name': 'Veggie Burger', 'description': 'Plant-based patty with fresh vegetables', 'price': 140, 'category': 'main_course', 'is_vegetarian': True, 'preparation_time': 8},
                    {'name': 'French Fries (Large)', 'description': 'Crispy golden fries with salt', 'price': 90, 'category': 'snacks', 'is_vegetarian': True, 'preparation_time': 5},
                    {'name': 'Chicken Nuggets (8 pcs)', 'description': 'Crispy chicken pieces with dipping sauce', 'price': 140, 'category': 'snacks', 'is_vegetarian': False, 'preparation_time': 6},
                    {'name': 'Chocolate Milkshake', 'description': 'Rich chocolate milkshake with whipped cream', 'price': 120, 'category': 'beverages', 'is_vegetarian': True, 'preparation_time': 3},
                ]
            else:  # Thai
                menu_items = [
                    {'name': 'Pad Thai', 'description': 'Stir-fried noodles with shrimp, tofu, and peanuts', 'price': 280, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 15},
                    {'name': 'Green Curry Chicken', 'description': 'Spicy coconut curry with Thai herbs', 'price': 320, 'category': 'main_course', 'is_vegetarian': False, 'preparation_time': 20},
                    {'name': 'Tom Yum Soup', 'description': 'Spicy and sour soup with lemongrass and lime', 'price': 180, 'category': 'soups', 'is_vegetarian': True, 'preparation_time': 12},
                    {'name': 'Mango Sticky Rice', 'description': 'Sweet coconut rice with fresh mango slices', 'price': 160, 'category': 'desserts', 'is_vegetarian': True, 'preparation_time': 5},
                    {'name': 'Thai Fried Rice', 'description': 'Jasmine rice with Thai basil and vegetables', 'price': 220, 'category': 'main_course', 'is_vegetarian': True, 'preparation_time': 12},
                    {'name': 'Spring Rolls (5 pcs)', 'description': 'Fresh rolls with herbs and peanut sauce', 'price': 140, 'category': 'appetizers', 'is_vegetarian': True, 'preparation_time': 8},
                ]
            
            for item_data in menu_items:
                item = MenuItem(restaurant_id=restaurant.id, **item_data)
                db.session.add(item)
        
        # Create a demo user
        demo_user = User.query.filter_by(email='demo@example.com').first()
        if not demo_user:
            demo_user = User(
                username='demo_user',
                email='demo@example.com',
                full_name='Demo User',
                phone='1234567890',
                address='123 Demo Street, Demo City',
                is_active=True
            )
            demo_user.set_password('password123')
            db.session.add(demo_user)
        
        db.session.commit()
        print("Sample data populated successfully!")

if __name__ == '__main__':
    populate_sample_data()
