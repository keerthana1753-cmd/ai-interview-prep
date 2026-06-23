# 🎯 AI Interview Prep Assistant

An interactive web application built with Python and Streamlit designed to help aspiring professionals practice their interview answers, track their progress, and build confidence for their next big interview. 

---

## 🚀 Features

* **Role Selection:** Choose target roles (like Data Scientist) to get relevant, tailored interview questions.
* **Progress Tracking:** Live dashboard showing total questions, answered counts, remaining tasks, and completion percentage.
* **Interactive Workspace:** Dedicated answering blocks for each question with built-in tips (like using the STAR method).
* **Local Data Saving:** Securely export your interview preparation sessions directly to a CSV file with a single click.

---

## 🛠️ Project Structure

The repository consists of the following core modules:
* `app.py` - The main Streamlit user interface and application lifecycle logic.
* `questions.py` - Houses the curated list of role-specific interview questions.
* `utils.py` - Helper functions for managing state and data exports.
* `requirements.txt` - Lists the dependencies needed to run the project.

---

## 📦 Installation & Setup

To run this application locally on your machine, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/keerthana1753-cmd/ai-interview-prep.git](https://github.com/keerthana1753-cmd/ai-interview-prep.git)
   cd ai-interview-prep
2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
3. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
