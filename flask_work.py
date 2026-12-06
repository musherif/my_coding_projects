from flask import Flask, jsonify, request

app = Flask(__name__)

# product database
products = [
    {"id": 1, "name": "Cap", "price": 5000, "stock": 10},
    {"id": 2, "name": "Jean", "price": 8000, "stock": 5},
    {"id": 3, "name": "Shoe", "price": 15000, "stock": 3},
    {"id": 4, "name": "Shirt", "price": 7000, "stock": 12},
    {"id": 5, "name": "Bag", "price": 12000, "stock": 7},
    {"id": 6, "name": "Watch", "price": 20000, "stock": 4},
    {"id": 7, "name": "Sunglasses", "price": 6000, "stock": 15},
    {"id": 8, "name": "Belt", "price": 4000, "stock": 20},
    {"id": 9, "name": "Hoodie", "price": 18000, "stock": 6},
    {"id": 10, "name": "Sneakers", "price": 25000, "stock": 2},
]

@app.route('/')
def home():
    return "<h1>welcome to my shop API ! go to /products</h1>"
# 1. GET all products - to see products
@app.route("/products")
def get_products():
    return jsonify(products)
# 2. GET one product - using for loop + if 
@app.route("/products/<int:product_id>")
def get_one_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return jsonify(product)
    return jsonify({"error": "Product not found"})

# 3. POST add new product - using def + dict
@app.route("/products", methods=["POST"])
def add_product():
    new_product = request.get_json()
    products.append(new_product)
    return jsonify({"message": "Product added!", "product": new_product})

# 4. BUY product - using while logic + if
@app.route("/buy/<int:product_id>")
def buy_product(product_id):
    for product in products:
        if product["id"] == product_id:
            if product["stock"] > 0:
                product["stock"] = product["stock"] - 1
                return jsonify({"message": f"You bought {product['name']}", "left": product["stock"]})
            else:
                return jsonify({"error": "Out of stock"})
    return jsonify({"error": "Not found"})

app.run(debug=True)