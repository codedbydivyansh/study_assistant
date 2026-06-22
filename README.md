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

## Prompt Engineering Writeup

### 1. What role did you assign in your system prompt, and why did you choose that framing?

I assigned the model the role of an **expert study planner and tutor**. This framing encourages the model to behave like an educational assistant rather than a general chatbot. By defining a specific role, the responses become more focused on generating structured study plans and answering academic questions in a concise and helpful manner.

### 2. What format did you specify for the study plan output, and how did you enforce it in the prompt?

I instructed the model to generate **5–8 important subtopics**, arrange them in a **recommended learning order**, and provide a **one-line description** for each subtopic. I enforced this by explicitly including formatting requirements and constraints in the system prompt, such as using headings and bullet points and keeping the responses concise. These instructions made the outputs more consistent and easier to follow.

### 3. What happens if you remove the system prompt entirely?

After removing the system prompt, the model still generated a study plan, but the output became less consistent and more verbose. The responses often included unnecessary explanations and sometimes ignored the requested structure, making the study plans less organized and predictable.

---

## 📸 Screenshots

### Study Plan Generation

![alt text](<Screenshot 2026-06-22 231347.png>)

### Follow-up Questions

![alt text](<Screenshot 2026-06-22 231605.png>)

### Session Summary

![alt text](<Screenshot 2026-06-22 231706.png>)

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
