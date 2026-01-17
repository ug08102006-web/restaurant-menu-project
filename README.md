# 🍽️ Bella Cucina - Restaurant Menu Website

A professional, modern restaurant menu website built with Flask (Python) backend and HTML/CSS frontend.

## 📋 Features

✅ **Flask Backend** - Clean Python backend with structured menu data  
✅ **Responsive Design** - Works perfectly on mobile, tablet, and desktop  
✅ **Modern UI/UX** - Warm color scheme with smooth animations  
✅ **Category Organization** - Menu items organized by Starters, Main Course, Desserts, and Drinks  
✅ **Special Dishes** - Highlighted chef's special items with badges  
✅ **Interactive Elements** - Hover effects and "Add to Order" buttons  
✅ **SEO Optimized** - Proper meta tags and semantic HTML  
✅ **Accessibility** - Keyboard navigation and reduced motion support  

## 🗂️ Project Structure

```
gym web/
├── app.py                  # Flask application (backend)
├── templates/
│   └── index.html         # Main HTML template
├── static/
│   └── style.css          # CSS styles
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🚀 How to Run the Application

### Prerequisites
- Python 3.7 or higher installed on your system
- pip (Python package installer)

### Step 1: Install Dependencies

Open your terminal/command prompt in the project directory and run:

```bash
pip install -r requirements.txt
```

Or install Flask directly:

```bash
pip install Flask
```

### Step 2: Run the Flask Application

```bash
python app.py
```

### Step 3: Access the Website

Open your web browser and navigate to:

```
http://localhost:5000
```

or

```
http://127.0.0.1:5000
```

The website should now be running! 🎉

## 🛑 Stopping the Server

Press `Ctrl + C` in the terminal to stop the Flask development server.

## 🎨 Customization

### Modify Menu Items

Edit the `menu_data` dictionary in `app.py`:

```python
menu_data = {
    "Category Name": [
        {
            "name": "Dish Name",
            "description": "Dish description",
            "price": "$XX.XX",
            "special": True/False
        }
    ]
}
```

### Change Colors

Edit CSS variables in `static/style.css`:

```css
:root {
    --primary-color: #c94a1e;
    --primary-dark: #a03818;
    /* ... more variables */
}
```

### Update Restaurant Information

Edit the footer section in `templates/index.html` to update:
- Restaurant name
- Address
- Phone number
- Email
- Opening hours

## 📱 Responsive Breakpoints

- **Desktop**: 1200px and above
- **Tablet**: 768px - 1199px
- **Mobile**: Below 768px

## 🎯 Key Technologies

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Fonts**: Google Fonts (Playfair Display, Poppins)
- **Design**: CSS Grid, Flexbox, CSS Variables

## 📝 Notes

- The "Order Now" and "Add to Order" buttons are UI-only (no backend functionality)
- Debug mode is enabled in `app.py` - disable for production
- All menu data is stored in-memory (consider using a database for production)

## 🔧 Troubleshooting

**Port already in use?**
Change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use different port
```

**Flask not found?**
Make sure you've installed Flask:
```bash
pip install Flask
```

## 📄 License

This project is open source and available for personal and commercial use.

---

**Crafted with ❤️ for food lovers everywhere!**
