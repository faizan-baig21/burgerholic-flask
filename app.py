from flask import Flask, render_template

app = Flask(__name__)

# Mock Database
menu = {
    "beef": [
        {"name": "The Classic Beast", "price": "$12", "desc": "Double patty with cheddar."},
        {"name": "Smokey BBQ", "price": "$14", "desc": "Beef with onion rings and BBQ sauce."}
    ],
    "chicken": [
        {"name": "Spicy Zinger", "price": "$10", "desc": "Crispy chicken with jalapeños."},
        {"name": "Grilled Herb", "price": "$11", "desc": "Tender chicken with garlic mayo."}
    ]
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/category/<type>')
def category(type):
    items = menu.get(type, [])
    return render_template('category.html', category=type, items=items)

if __name__ == '__main__':
    app.run(debug=True)