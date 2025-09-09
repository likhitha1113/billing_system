# 💼 Customer Billing and Invoice Management System

## 📖 Overview
This project demonstrates a Customer Billing and Invoice Management System implemented using two database technologies: **MySQL** and **MongoDB**. It automates billing operations for service and retail businesses, enabling structured customer records, itemized invoices, tax and discount calculations, payment tracking, and invoice status updates.

By building the same system in both relational (MySQL) and document-based (MongoDB) models, this project highlights the strengths and trade-offs of each approach.

---

## 🧠 Features
- Customer and item management
- Invoice generation with tax and discount calculations
- Payment tracking with status updates (`Unpaid`, `Partially Paid`, `Paid`)
- Invoice summary and reporting
- Data integrity through constraints (MySQL) and embedded documents (MongoDB)

---

## 🛠️ Technologies Used

| Component      | MySQL Version | MongoDB Version |
|----------------|---------------|-----------------|
| Database       | MySQL 8.x     | MongoDB 6.x     |
| Query Language | SQL           | MongoDB Shell   |
| Tools          | MySQL Workbench / CLI | MongoDB Compass / CLI |

---

## 🗃️ ER Diagram Reference
The system is based on a normalized ER diagram with the following entities:
- **Customer**
- **Item**
- **Invoice**
- **Invoice_Items**
- **Payment**
- **Discount**

---

## 🔷 MySQL Implementation

### ✅ Schema Design
- `Customers`
- `Items`
- `Invoices`
- `Invoice_Items`
- `Payments`

### ✅ Stored Procedures
- `Generate_Invoice`
- `Process_Payment`
- `Customer_Invoice_Summary`
- `Cancel_Invoice`
- `Update_Invoice_Item`

### ✅ View
- `Invoice_Details`

### ✅ Sample Queries
```sql
CALL Generate_Invoice(1, '1,2', '1,2', 500.00);
CALL Process_Payment(1, 50000.00);
CALL Customer_Invoice_Summary(1);
SELECT * FROM Invoice_Details WHERE invoice_id = 1;
