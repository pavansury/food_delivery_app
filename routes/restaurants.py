from flask import Blueprint, render_template, request, jsonify
from models import Restaurant, MenuItem

restaurants_bp = Blueprint('restaurants', __name__)

@restaurants_bp.route('/restaurants')
def list_restaurants():
    page = request.args.get('page', 1, type=int)
    cuisine = request.args.get('cuisine', '')
    search = request.args.get('search', '')
    
    query = Restaurant.query.filter_by(is_active=True)
    
    if cuisine:
        query = query.filter_by(cuisine_type=cuisine)
    
    if search:
        query = query.filter(Restaurant.name.contains(search))
    
    restaurants = query.paginate(
        page=page, per_page=12, error_out=False
    )
    
    cuisines = ['indian', 'chinese', 'italian', 'mexican', 'thai', 'american', 'mediterranean', 'japanese', 'fast_food']
    
    return render_template('restaurant/list.html', 
                         restaurants=restaurants, 
                         cuisines=cuisines,
                         current_cuisine=cuisine,
                         search_query=search)

@restaurants_bp.route('/restaurant/<int:restaurant_id>')
def restaurant_detail(restaurant_id):
    restaurant = Restaurant.query.get_or_404(restaurant_id)
    
    # Group menu items by category
    menu_categories = {}
    menu_items = MenuItem.query.filter_by(restaurant_id=restaurant_id, is_available=True).all()
    
    for item in menu_items:
        category = item.category or 'other'
        if category not in menu_categories:
            menu_categories[category] = []
        menu_categories[category].append(item)
    
    return render_template('restaurant/detail.html', 
                         restaurant=restaurant, 
                         menu_categories=menu_categories)