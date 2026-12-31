# 🧠 NLP App – Named Entity Recognition (NER) Web Application

## 📌 Overview

This project is a **Flask-based web application** that demonstrates **Named Entity Recognition (NER)** using Natural Language Processing (NLP).

Users can:

* 🔐 Register and log in
* ✍️ Input custom text
* 🧠 Extract named entities like **Person, Organization, Location (GPE)**

---

## 🌐 Live Demo

👉 https://flask-app-vdrj.onrender.com

---

## Screenshots

### Login Authentication
![Login Authentication](screenshots/login.png)

### Home
![Home](screenshots/home2.png)

### User Entry
![User Entry](screenshots/user_entry.png)

### Result
![Result](screenshots/result.png)

## 🚀 Features

* 🔐 User Authentication (Register & Login)
* 🧾 Named Entity Recognition (NER)
* 🧠 NLP powered by NLTK
* 🎨 Clean and responsive UI
* 🔒 Session-based access control
* 📊 Results displayed in structured table format

---

## 🧠 What is NER?

Named Entity Recognition (NER) is a Natural Language Processing technique used to identify and classify important information in text.

### Example:

**Input:**

```
I am Shubham Upadhyay from India
```

**Output:**

* Shubham Upadhyay → PERSON
* India → GPE

---

## ⚙️ Tech Stack

* **Backend:** Python, Flask
* **Frontend:** HTML, CSS (Jinja2 Templates)
* **NLP Library:** NLTK
* **Deployment:** Render
* **Database:** Custom module (`db.py`)

---

## 📁 Project Structure

```
project/
│
├── app.py
├── db.py
├── static/
│   └── styles.css
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── profile.html
│   └── ner.html
└── README.md
```

---

## 🔧 Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/crazyshubham/Flask-App.git
cd Flask-App
```

### 2️⃣ Install dependencies

```
pip install flask nltk
```

### 3️⃣ Download NLTK data

```
import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
nltk.download('maxent_ne_chunker')
nltk.download('words')
```

### 4️⃣ Run the application

```
python app.py
```

### 5️⃣ Open in browser

```
http://127.0.0.1:5000/
```

---

## 🔐 Authentication Flow

1. User registers
2. Data stored using `db.py`
3. User logs in
4. Session is created
5. Access granted to protected pages

---

## 🔍 How NER Works

1. Text input from user
2. Tokenization using `word_tokenize`
3. POS tagging using `pos_tag`
4. Chunking using `ne_chunk`
5. Extract entities and display results

---

## 📊 Example Output

| # | Entity           | Type   |
| - | ---------------- | ------ |
| 1 | Shubham Upadhyay | PERSON |
| 2 | India            | GPE    |

---

## ⚠️ Limitations

* Uses basic NLTK model (limited accuracy)
* Accounts use salted scrypt hashes in SQLite.
* Basic UI design

---

## 🔮 Future Improvements

* Add verified account recovery.
* 🤖 Upgrade to SpaCy / Transformers
* 🎨 Improve UI (React / Tailwind)
* 📊 Add more NLP features:

  * Sentiment Analysis
  * Text Summarization
* ☁️ Enhance deployment (Docker, AWS)

---

## 👨‍💻 Author

**Shubham Upadhyay**

---

## 📜 License

This project is for **educational purposes only**.

## Account storage

Set SECRET_KEY to a strong random secret shared by all production workers.
Without it, sessions expire on restart and may fail across workers.
Set ACCOUNT_DB to a private persistent SQLite path on the server (default instance/accounts.sqlite3).
Use Python 3.11+ and run python -m unittest before deployment.

The old JSON accounts are retired. Register again with a new password.
Change any reused passwords elsewhere. Removing the file does not erase Git history.
