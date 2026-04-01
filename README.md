# **📧 Email Spam Detection System – HAL Project** 

# **Full Stack Machine Learning Web Application**

---

## **📌 Task Objective**

Develop a full stack web application that can automatically classify email messages as Spam or Not Spam using Machine Learning techniques. The system is designed to work completely offline using a local database and locally trained model.

---

## **📁 Dataset**

The dataset used in this project is a spam email dataset stored locally.

### File: dataset/spam.csv

### Key Columns:

- **Message / Text – Email content**
- **Label – Spam or Not Spam**

The dataset is used to train the machine learning model for accurate classification.

---

## **🛠 Tools & Technologies**
- Python
- Flask (Web Framework)
- SQLite (Local Database)
- Pandas
- Scikit-learn
- HTML
- CSS

---

## **⚙ Features**
- User Registration & Login System
- Email Spam Detection (Manual Input)
- Dataset Upload & Bulk Prediction
- Machine Learning Model Integration
- Clean and Professional UI
- Offline Functionality (No Cloud / XAMPP)

---

## **📊 System Modules**

- User Authentication Module
- Handles registration and login using SQLite database.
- User Interface Module
- Provides web pages for user interaction (login, register, spam checker).
- Text Preprocessing Module
- Cleans text by removing stopwords, special characters, and applies stemming.
- Feature Extraction Module
- Converts text into numerical format using vectorization.
- Spam Detection Module
- Uses trained ML model (spam_model.pkl) to classify messages.
- Result Display Module
- Shows output as Spam (red) or Not Spam (green).
- Admin Module
- Allows monitoring and control of system activities.

---

## **📂 Project Structure**
  Email Spam Detection Project/
  
│

├── dataset/

│   └── spam.csv

│

├── static/

│   ├── bg (background image)

│   └── style.css

│
├── templates/

│   ├── admin.html

│   ├── home.html

│   ├── index.html

│   ├── login.html

│   └── register.html

│

├── app.py

├── train_model.py

├── spam_model.pkl

├── vectorizer.pkl

├── users.db

---

## **▶ How to Run**

### **1. Install dependencies**
pip install flask pandas scikit-learn nltk

### **2. Run the Application**
python app.py

### **3. Open in Browser**
http://127.0.0.1:5000/

---

## **📊 Output**

- Login & Registration Pages
- Spam Detection Interface
- Spam / Not Spam Result Display
- Dataset Prediction Output

---

## **📈 Conclusion**

This project demonstrates how machine learning can be integrated with web technologies to build a practical application for spam detection. The system works efficiently in an offline environment and provides accurate classification of email messages.

---

## **🚀 Future Enhancements**

- Real-time email integration
- AI-based advanced models
- Multi-language support
- Cloud deployment
- User feedback learning system

---

## **✨ Author**

**Sanjana S M**

**HAL Project – Final Semester**
