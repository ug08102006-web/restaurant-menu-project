from flask import Flask, render_template, session, redirect, url_for, request, jsonify

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'super_secret_key_for_gym_web_restaurant' # Required for session

# Menu data structure
menu_data = {
    "Starters": [
        {
            "name": "Bruschetta Trio",
            "description": "Three varieties of toasted bread topped with fresh tomatoes, basil, and mozzarella",
            "price": "$12.99",
            "special": True
        },
        {
            "name": "Crispy Calamari",
            "description": "Lightly fried squid rings served with marinara sauce and lemon wedges",
            "price": "$14.99",
            "special": False
        },
        {
            "name": "Stuffed Mushrooms",
            "description": "Button mushrooms filled with garlic herb cream cheese and breadcrumbs",
            "price": "$10.99",
            "special": False
        },
        {
            "name": "Caesar Salad",
            "description": "Crisp romaine lettuce with parmesan, croutons, and classic Caesar dressing",
            "price": "$9.99",
            "special": False
        },
        {
            "name": "Salad",
            "description": "Crisp lettuce with parmesan, croutons, and classic Caesar dressing",
            "price": "$49.99",
            "special": False
        }
    ],
    "Main Course": [
        {
            "name": "Grilled Ribeye Steak",
            "description": "12oz premium ribeye with garlic butter, served with mashed potatoes and vegetables",
            "price": "$32.99",
            "special": True
        },
        {
            "name": "Lobster Linguine",
            "description": "Fresh lobster tail with linguine pasta in a creamy white wine sauce",
            "price": "$28.99",
            "special": True
        },
        {
            "name": "Chicken Parmesan",
            "description": "Breaded chicken breast topped with marinara and melted mozzarella",
            "price": "$22.99",
            "special": False
        },
        {
            "name": "Vegetarian Risotto",
            "description": "Creamy arborio rice with seasonal vegetables and parmesan cheese",
            "price": "$18.99",
            "special": False
        },
        {
            "name": "Grilled Salmon",
            "description": "Atlantic salmon fillet with lemon butter sauce, asparagus, and wild rice",
            "price": "$26.99",
            "special": False
        }
    ],
    "Desserts": [
        {
            "name": "Tiramisu",
            "description": "Classic Italian dessert with coffee-soaked ladyfingers and mascarpone cream",
            "price": "$8.99",
            "special": True
        },
        {
            "name": "Chocolate Lava Cake",
            "description": "Warm chocolate cake with a molten center, served with vanilla ice cream",
            "price": "$9.99",
            "special": False
        },
        {
            "name": "New York Cheesecake",
            "description": "Rich and creamy cheesecake with graham cracker crust and berry compote",
            "price": "$7.99",
            "special": False
        },
        {
            "name": "Crème Brûlée",
            "description": "Vanilla custard with a caramelized sugar crust",
            "price": "$8.99",
            "special": False
        }
    ],
    "Drinks": [
        {
            "name": "Fresh Lemonade",
            "description": "House-made lemonade with fresh mint",
            "price": "$4.99",
            "special": False
        },
        {
            "name": "Iced Coffee",
            "description": "Cold brew coffee served over ice with your choice of milk",
            "price": "$5.99",
            "special": False
        },
        {
            "name": "Mango Smoothie",
            "description": "Tropical mango blended with yogurt and honey",
            "price": "$6.99",
            "special": False
        },
        {
            "name": "Italian Soda",
            "description": "Sparkling water with flavored syrup and cream",
            "price": "$4.99",
            "special": False
        }
    ]
}

# --- Context Processor ---
@app.context_processor
def inject_cart_count():
    """Available in all templates automatically"""
    cart = session.get('cart', [])
    return dict(cart_count=len(cart))

# --- Routes ---

@app.route('/')
def home():
    """Render the Home page"""
    return render_template('home.html')

@app.route('/menu')
def menu():
    """Render the Menu page"""
    return render_template('menu.html', menu=menu_data)

@app.route('/about')
def about():
    """Render the About page"""
    return render_template('about.html')

@app.route('/contact')
def contact():
    """Render the Contact page"""
    return render_template('contact.html')

# --- Cart Logic ---

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    """Add item to session cart via AJAX"""
    data = request.json
    item_name = data.get('name')
    item_price = data.get('price')
    
    if 'cart' not in session:
        session['cart'] = []
    
    # Clean price string (remove $)
    try:
        price_float = float(item_price.replace('$', ''))
    except:
        price_float = 0.0
    
    session['cart'].append({
        'name': item_name,
        'price': item_price,
        'price_float': price_float
    })
    session.modified = True
    
    return jsonify({'success': True, 'cart_count': len(session['cart'])})

@app.route('/cart')
def cart():
    """Render Cart Page"""
    cart_items = session.get('cart', [])
    total = sum(item['price_float'] for item in cart_items)
    return render_template('cart.html', cart=cart_items, total=total)

@app.route('/clear_cart')
def clear_cart():
    """Clear all items from cart"""
    session.pop('cart', None)
    return redirect(url_for('cart'))

@app.route('/remove_item/<int:index>')
def remove_item(index):
    """Remove specific item by index"""
    if 'cart' in session and 0 <= index < len(session['cart']):
        session['cart'].pop(index)
        session.modified = True
    return redirect(url_for('cart'))

@app.route('/place_order')
def place_order():
    """Simulate placing an order"""
    session.pop('cart', None)
    # In a real app, you would save to database here
    return render_template('order_success.html')

# Run the Flask application
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
