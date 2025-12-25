# 🚀 Serverless Expense Tracker (AWS)

A fully serverless expense management application built using AWS services.  
This project performs complete CRUD operations with proper CORS handling and real-time alerts.

---

## 🧩 Architecture
- **Frontend**: HTML, CSS, JavaScript (Hosted on S3)
- **Backend**: AWS Lambda (Python)
- **API**: Amazon API Gateway (REST API)
- **Database**: Amazon DynamoDB
- **Alerts**: Amazon SNS (expense > ₹5000)
- **Security**: IAM roles & policies

---

## ✨ Features
- ✅ Add Expense
- ✅ View All Expenses
- ✅ Update Expense
- ✅ Delete Expense
- ✅ SNS alert for high expenses
- ✅ Proper CORS handling (PUT / DELETE supported)
- ✅ Fully serverless (no EC2)

---

## 🛠️ AWS Services Used
- AWS Lambda
- API Gateway
- DynamoDB
- SNS
- IAM
- Amazon S3

---

## 🧪 API Endpoints

| Method | Endpoint | Description |
|------|--------|------------|
| POST | /expense | Create expense |
| GET | /expense | Get all expenses |
| PUT | /expense | Update expense |
| DELETE | /expense?expense_id= | Delete expense |

---

## 🖥️ Frontend
Simple SPA using HTML, CSS, and JavaScript  
Hosted on **Amazon S3 (Static Website Hosting)**

---

## 🧠 Key Learnings
- Browser preflight (OPTIONS) handling
- CORS debugging in API Gateway
- Lambda Proxy Integration
- Real-world AWS troubleshooting

