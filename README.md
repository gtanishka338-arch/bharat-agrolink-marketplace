# Bharat Agrolink - Mini Agriculture Marketplace

## Project Description
Bharat Agrolink is a web-based agriculture marketplace developed using Python Flask. It allows customers to browse agricultural products, filter products by category, and manage a shopping cart.

## Technologies Used
- Python
- Flask
- HTML
- CSS
- JSON API

## Features
- Product listing with images, prices and stock
- Category-based product filtering
- Add products to cart
- Increase and decrease product quantity
- Stock availability restrictions
- Seller-wise product grouping
- Automatic subtotal calculation
- 18% GST calculation
- Final order total calculation
- Product listing API

## How to Run the Project

1. Install Python.
2. Install Flask using:

   pip install flask

3. Open the project folder in VS Code.
4. Run the following command:

   python app.py

5. Open the browser and visit:

   http://127.0.0.1:5000/

## API Endpoint

Product Listing API:

http://127.0.0.1:5000/api/products

This API returns product details in JSON format.

## Price Calculation

- Subtotal = Price × Quantity
- GST = 18% of Subtotal
- Final Total = Subtotal + GST

## Project Structure

- app.py - Backend logic and API
- templates - HTML files
- static - CSS and product images
- README.md - Project documentation

## Implementation Logic

- Products are stored in a Python list of dictionaries.
- Flask routes handle product listing and cart operations.
- The category filter displays products belonging to the selected category.
- The cart stores product IDs and their quantities.
- Quantity cannot exceed the available product stock.
- Selected products are grouped according to their sellers.
- Subtotal is calculated by multiplying price by quantity.
- GST is calculated at 18% of the subtotal.
- Final total is calculated by adding GST to the subtotal.
- The /api/products endpoint returns product data in JSON format.

## Limitations

- The cart uses temporary in-memory storage and resets when the
  Flask application restarts.
- GST calculation is simplified for this technical assessment.