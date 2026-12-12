# 🏛️ Zero-Staff Smart Library System (AI Face Recognition + AI Librarian Agent)

An autonomous, 24/7 Smart Library Management System powered by **Computer Vision (DeepFace)**, **Agentic Generative AI (Google Gemini API)**, and **SQLite**, featuring a real-time **Streamlit Admin Dashboard**.

---

## ✨ Key Features
* **🔐 Biometric Entry Gate:** Automated student identity verification via webcam using `DeepFace (Facenet512)`.
* **🤖 AI Librarian Agent:** Conversational assistant built with `Google Gemini API` (`Function Calling`) that searches books, provides exact shelf locations, and processes book issue/return transactions autonomously.
* **🔊 Offline Voice Interaction:** Real-time spoken responses using `pyttsx3`.
* **📊 Admin & Analytics Dashboard:** Interactive `Streamlit` web UI to view book inventory, add new books, inspect transaction history, and view registered students.

---

## 🛠️ Tech Stack
* **Language:** Python 3.14
* **Face Recognition:** OpenCV, DeepFace (`Facenet512`)
* **Generative AI:** Google GenAI SDK (`gemini-3.5-flash-lite`)
* **Database:** SQLite3
* **Dashboard UI:** Streamlit, Pandas
* **Text-to-Speech:** pyttsx3

---

## 🚀 How to Run Locally

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Setup Environment Variables:**
   Create a `.env` file in the root directory and add your Gemini API Key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```
3. **Initialize Database & Register Student:**
   ```bash
   python step3_setup_database.py
   python step2_register_student.py
   ```
4. **Launch Smart Library System:**
   ```bash
   python main_smart_library.py
   ```
5. **Launch Admin Dashboard:**
   ```bash
   streamlit run library_dashboard.py
   ```

---
👨‍💻 **Developed by:** Ankit Bauri
