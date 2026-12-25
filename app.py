from flask import Flask, render_template, redirect, url_for, request , jsonify

app = Flask(__name__)
cart = {}

products = [
    {
        "id": 1,
        "name": "Wheat Seeds",
        "seller": "Seller A",
        "category": "Seeds",
        "price": 500,
        "stock": 10,
        "image": "Wheat.jpg"
    },
    {
        "id": 2,
        "name": "Urea Fertilizer",
        "seller": "Seller B",
        "category": "Fertilizers",
        "price": 300,
        "stock": 5,
        "image": "urea.jpg"
    },
    {
        "id": 3,
        "name": "Mustard Seeds",
        "seller": "Seller A",
        "category": "Seeds",
        "price": 700,
        "stock": 0,
        "image": "mustard22.jpg"
    }
]

@app.route("/")
def home():

    subtotal = 0
    seller_groups = {}

    for product in products:
        quantity = cart.get(product["id"], 0)

        if quantity > 0:
            seller = product["seller"]
            item_total = product["price"] * quantity

            subtotal += item_total

            if seller not in seller_groups:
                seller_groups[seller] = []

            seller_groups[seller].append({
                "name": product["name"],
                "quantity": quantity,
                "total": item_total
            })

    gst = subtotal * 0.18
    total = subtotal + gst
    category = request.args.get("category", "All")

    if category == "All":
        filtered_products = products
    else:
        filtered_products = [
            product for product in products
            if product["category"] == category
        ]
    return render_template(
        "index.html",
        products=filtered_products,
        cart=cart,
        seller_groups=seller_groups,
        subtotal=subtotal,
        gst=gst,
        total=total,
        category=category
    )
@app.route("/add/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):

    for product in products:

        if product["id"] == product_id:

            current_quantity = cart.get(product_id, 0)

            if current_quantity < product["stock"]:
                cart[product_id] = current_quantity + 1

            break

    return redirect(url_for("home"))

@app.route("/increase/<int:product_id>", methods=["POST"])
def increase_quantity(product_id):
    for product in products:
        if product["id"] == product_id:
            current_quantity = cart.get(product_id, 0)

            if current_quantity < product["stock"]:
                cart[product_id] = current_quantity + 1

            break

    return redirect(url_for("home"))


@app.route("/decrease/<int:product_id>", methods=["POST"])
def decrease_quantity(product_id):
    if product_id in cart:
        cart[product_id] -= 1

        if cart[product_id] <= 0:
            del cart[product_id]

    return redirect(url_for("home"))

@app.route("/api/products", methods=["GET"])
def get_products():
    return jsonify(products)

if __name__ == "__main__":
    app.run(debug=True)