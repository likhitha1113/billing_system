from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from datetime import datetime
from bson import ObjectId

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["billing_system"]

@app.route('/')
def index():
    customers = list(db.customers.find())
    items = list(db.items.find())
    return render_template("index.html", customers=customers, items=items)

@app.route('/add_invoice', methods=['POST'])
def add_invoice():
    customer_id = ObjectId(request.form['customer_id'])
    item_ids = request.form.getlist('item_id')
    quantities = request.form.getlist('quantity')

    invoice_items = []
    total_amount = 0

    for i in range(len(item_ids)):
        item = db.items.find_one({"item_id": int(item_ids[i])})
        quantity = int(quantities[i])
        price = item['price']
        tax = item['tax_percent']
        subtotal = (price * quantity) + (price * quantity * tax / 100)

        invoice_items.append({
            "item_id": item['item_id'],
            "item_name": item['item_name'],
            "quantity": quantity,
            "price": price,
            "tax_percent": tax,
            "subtotal": subtotal
        })
        total_amount += subtotal

    invoice_doc = {
        "invoice_id": db.invoices.count_documents({}) + 1,
        "customer_id": customer_id,
        "date": datetime.now(),
        "items": invoice_items,
        "discount": 0.0,
        "total_amount": total_amount,
        "payment_status": "Unpaid"
    }

    db.invoices.insert_one(invoice_doc)
    return redirect('/')

@app.route('/view_customer/<cid>')  # cid is a string
def view_customer(cid):
    customer = db.customers.find_one({"_id": ObjectId(cid)})
    invoices = list(db.invoices.find({"customer_id": ObjectId(cid)}))
    return render_template("view_customer.html", customer=customer, invoices=invoices)


@app.route('/mark_paid/<int:invoice_id>')
def mark_paid(invoice_id):
    db.invoices.update_one({"invoice_id": invoice_id}, {"$set": {"payment_status": "Paid"}})
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)

