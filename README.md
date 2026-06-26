# InterviewIQ – AI-Powered Interview Preparation Simulator

## 🚀 Project Overview

**InterviewIQ** is an AI-powered interview preparation platform that simulates realistic job interviews using **Generative AI**. The application generates role-specific interview questions, evaluates candidate responses, asks intelligent follow-up questions when necessary, and provides detailed scoring and feedback to help users improve their interview performance.

Built using **Flask**, **SQLite**, and **Groq's LLaMA 3.1-8B Instant** model, InterviewIQ delivers lightning-fast interview simulations with adaptive difficulty and persistent session history.

---

## 🎯 Features

* 🤖 AI-generated interview questions
* 💼 15+ job roles supported
* 📈 7 experience levels
* 🧠 Five interview question categories

  * Behavioral (STAR)
  * Technical
  * Situational
  * Culture Fit
  * Problem Solving
* 🔄 Intelligent Follow-Up Engine
* 📊 AI-powered scoring system
* 📝 Personalized written feedback
* ⚡ Streaming question generation
* 📂 Session history using SQLite
* 🌙 Modern Glassmorphism UI
* 📱 Responsive design

---

## 🏗️ Technical Architecture

```
Frontend (HTML/CSS/JavaScript)
            │
            ▼
      Flask Backend
            │
 ┌──────────┼──────────┐
 │          │          │
 ▼          ▼          ▼
Question  Follow-Up  Scoring
Generator   Engine   System
            │
            ▼
     Groq LLaMA 3.1
      8B Instant API
            │
            ▼
      SQLite Database
```

---

## 🛠️ Tech Stack

* Python
* Flask
* Groq API
* LLaMA 3.1-8B Instant
* SQLite
* HTML5
* CSS3
* JavaScript (ES6)
* Jinja2
* python-dotenv
* Git
* GitHub
* Vibe Coding

---

## 📂 Project Structure

```
InterviewIQ/
│
├── app.py
├── db.py
├── prompts.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── session.html
│   └── report.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── interview.db
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/InterviewIQ.git

cd InterviewIQ
```

---

### 2. Create Virtual Environment

**Windows**

```bash
python -m venv env

env\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv env

source env/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Create Environment Variables

Create a file named **.env**

```env
GROQ_API_KEY=your_groq_api_key

FLASK_SECRET_KEY=your_secret_key
```

---

### 5. Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

## 📋 Application Workflow

### Step 1

User selects:

* Target Job Role
* Experience Level

↓

### Step 2

Flask creates a new interview session.

↓

### Step 3

Groq LLaMA generates a role-specific interview question.

↓

### Step 4

User submits an answer.

↓

### Step 5

Follow-Up Engine determines whether additional probing is required.

↓

### Step 6

AI evaluates the response across:

* Clarity
* Depth
* Relevance

↓

### Step 7

Scores and feedback are stored in SQLite.

↓

### Step 8

After five questions, the final report is generated.

---

## 🧠 AI Modules

### Question Generator

* Role-aware question generation
* Difficulty adaptation
* Five interview categories
* Streaming responses

---

### Follow-Up Engine

* Detects incomplete answers
* Requests clarification
* Merges responses before evaluation

---

### Scoring & Feedback System

Evaluates every response using:

* Clarity
* Depth
* Relevance
* Overall Score (Out of 10)

Generates detailed written feedback for continuous improvement.

---

## 🗄️ Database

### Sessions Table

Stores:

* Session ID
* Role
* Level
* Completion Status
* Average Score
* Timestamp

### Answers Table

Stores:

* Question
* Candidate Answer
* Follow-Up Question
* Follow-Up Answer
* Clarity Score
* Depth Score
* Relevance Score
* Overall Score
* AI Feedback

---

## 📸 Screenshots

### Landing Page

* Role Selection
* Experience Level Selection
* Session History

---

### Live Interview

* Streaming Questions
* Follow-Up Detection
* Inline Score Reveal

---

### Report Dashboard

* Overall Score
* Per-Dimension Averages
* Detailed Feedback
* Previous Sessions

---

## 🎯 Future Enhancements

* 🎤 Voice-based interviews
* 📄 Resume-based personalized interviews
* 🌍 Multi-language support
* 📈 Performance analytics dashboard
* 📹 Video interview simulation
* ☁️ Cloud database integration
* 🔐 User authentication
* 📧 Email performance reports

---

## 🎓 Learning Outcomes

This project demonstrates practical implementation of:

* Generative AI Integration
* Prompt Engineering
* REST API Development
* Flask Web Development
* SQLite Database Design
* Server-Sent Events (Streaming)
* AI-powered Response Evaluation
* Session Management
* Frontend-Backend Integration
* Secure API Key Management

---

## 👨‍💻 Author

**Sahil Bhardwaj**

Final Year B.Tech CSE Student

Aspiring Data Scientist | AI/ML Enthusiast | Data Analyst

---
t to star the repository!
