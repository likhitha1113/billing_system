from flask import Flask, render_template, request, redirect
import mysql.connector
from datetime import datetime

app = Flask(__name__)

# MySQL Database connection
mysql_conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="likhitha",  # Replace with your MySQL password
    database="billingsystem"
)
mysql_cursor = mysql_conn.cursor(dictionary=True)

@app.route('/')
def index():
    mysql_cursor.execute("SELECT * FROM Customers")
    customers = mysql_cursor.fetchall()

    mysql_cursor.execute("SELECT * FROM Items")
    items = mysql_cursor.fetchall()

    return render_template("index.html", customers=customers, items=items)

@app.route('/add_invoice', methods=['POST'])
def add_invoice():
    customer_id = request.form.get('customer_id', '').strip()
    new_name = request.form.get('new_name', '').strip()
    new_phone = request.form.get('new_phone', '').strip()
    new_address = request.form.get('new_address', '').strip()

    if not customer_id and (not new_name or not new_phone):
        return "Error: Please select an existing customer or enter new customer details."

    if not customer_id and new_name and new_phone:
        insert_customer_query = """
            INSERT INTO Customers (name, phone, address)
            VALUES (%s, %s, %s)
        """
        mysql_cursor.execute(insert_customer_query, (new_name, new_phone, new_address))
        mysql_conn.commit()
        customer_id = mysql_cursor.lastrowid

    if not customer_id:
        return "Error: Please select an existing customer or enter new customer details."

    item_ids = request.form.getlist('item_id')
    quantities = request.form.getlist('quantity')

    item_ids_str = ""
    quantities_str = ""

    for i in range(len(item_ids)):
        if item_ids[i] and quantities[i]:
            try:
                int(item_ids[i])
                int(quantities[i])
                item_ids_str += item_ids[i] + ","
                quantities_str += quantities[i] + ","
            except ValueError:
                continue

    if not item_ids_str or not quantities_str:
        return "Error: Please select at least one valid item with quantity."

    item_ids_str = item_ids_str.rstrip(',')
    quantities_str = quantities_str.rstrip(',')
    discount = 0.00

    # Call stored procedure
    mysql_cursor.callproc('Generate_Invoice', [customer_id, item_ids_str, quantities_str, discount])
    mysql_conn.commit()

    # Fetch result from stored procedure
    invoice_id = None
    for result in mysql_cursor.stored_results():
        output = result.fetchone()
        print("Stored procedure output:", output)  # Debugging print
        if output and 'message' in output and 'Invoice ID' in output['message']:
            invoice_id = int(output['message'].split(':')[-1].strip())

    # Fallback if no message was returned
    if not invoice_id:
        mysql_cursor.execute("SELECT MAX(invoice_id) FROM Invoices WHERE customer_id=%s", (customer_id,))
        invoice_id = mysql_cursor.fetchone()['MAX(invoice_id)']

    # Fetch invoice details
    mysql_cursor.execute("""
    SELECT i.*, c.name AS customer_name
    FROM Invoices i
    JOIN Customers c ON i.customer_id = c.customer_id
    WHERE i.invoice_id = %s
    """, (invoice_id,))
    invoice = mysql_cursor.fetchone()


    mysql_cursor.execute("""
    SELECT ii.item_id, ii.quantity, i.price, i.name
    FROM Invoice_Items ii
    JOIN Items i ON ii.item_id = i.item_id
    WHERE ii.invoice_id = %s
    """, (invoice_id,))
    invoice_items = mysql_cursor.fetchall()

    return render_template('invoice_display.html', invoice=invoice, items=invoice_items)

'''
    return redirect('/')

@app.route('/view_customer/<int:cid>')
def view_customer(cid):
    mysql_cursor.execute("SELECT * FROM Customers WHERE customer_id = %s", (cid,))
    customer = mysql_cursor.fetchone()

    mysql_cursor.execute("SELECT * FROM Invoice_Details WHERE customer = (SELECT name FROM Customers WHERE customer_id = %s)", (cid,))
    invoices = mysql_cursor.fetchall()

    return render_template("view_customer.html", customer=customer, invoices=invoices)

@app.route('/mark_paid/<int:invoice_id>')
def mark_paid(invoice_id):
    mysql_cursor.callproc('Process_Payment', [invoice_id, 0.00])  # You may modify amount as needed
    mysql_conn.commit()
    return redirect('/')
'''
if __name__ == "__main__":
    app.run(debug=True)

