# 🤖 AI Study Assistant

An AI-powered command-line application that generates structured study plans and answers follow-up questions using Google's Gemini API. The assistant maintains conversation context throughout a session and provides a summary when the user exits.

---

## ✨ Features

* 📚 Generate personalized study plans for any subject or topic.
* 💬 Ask unlimited follow-up questions within the same session.
* 🧠 Maintains conversational context using Gemini's chat history.
* 📋 Displays a session summary on exit.
* 🎯 Uses prompt engineering to provide concise, structured educational responses.
* ⚡ Simple and interactive command-line interface.

---

## 🛠️ Technologies Used

* Python 3
* Google Gemini API
* `google-generativeai`
* `python-dotenv`
* Git & GitHub

---

## 📂 Project Structure

```text
study-assistant-cli/
│
├── main.py              # Main application logic
├── prompts.py           # System prompt for Gemini
├── requirements.txt     # Project dependencies
├── README.md            # Project documentation
├── .env.example         # Example environment variables
├── .gitignore           # Git ignored files
└── screenshots/         # Application screenshots
```

---

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/study-assistant-cli.git
cd study-assistant-cli
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Create a `.env` File

Create a `.env` file in the root directory and add:

```env
GEMINI_API_KEY=your_api_key_here
```

### 6. Run the Application

```bash
python main.py
```

---

## 💻 Sample Usage

```text
==================================================
🤖 AI Study Assistant
==================================================

Enter a subject or topic: Machine Learning

Study Plan:
1. Python Programming Fundamentals
2. Mathematics for Machine Learning
3. Data Preprocessing
4. Supervised Learning
5. Unsupervised Learning
6. Neural Networks
7. Model Evaluation

Ask: Explain supervised learning.
Ask: What should I learn before neural networks?
Ask: exit
```

---

## 📊 Session Summary

```text
==================================================
Session Summary
==================================================
Topic Studied   : Machine Learning
Questions Asked : 2
Thank you for using AI Study Assistant!
```

---

## 🧠 Prompt Engineering Decisions

### Role Assignment

The model is assigned the role of an **expert study planner and tutor** to ensure responses remain educational and focused.

### Structured Output

The prompt instructs the model to:

* Generate 5–8 subtopics.
* Provide one-line descriptions.
* Present content in a logical learning order.

### Constraints

The model is instructed to:

* Keep responses concise.
* Avoid unnecessary theory.
* Ignore unrelated requests.

These instructions improve consistency, readability, and the overall user experience.

---

## 📸 Screenshots

### Study Plan Generation

![Study Plan](screenshots/study-plan.png)

### Follow-up Questions

![Follow Up Questions](screenshots/follow-up-question.png)

### Session Summary

![Session Summary](screenshots/session-summary.png)

---

## 🔮 Future Improvements

* Save chat history to files.
* Export study plans as PDF.
* Add difficulty levels (Beginner, Intermediate, Advanced).
* Add support for multiple AI providers.
* Build a graphical user interface (GUI).

---

## 👨‍💻 Author

**Divyansh**

Built as a mini-project to explore:

* Generative AI APIs
* Prompt Engineering
* Python Development
* Git and GitHub Workflow
