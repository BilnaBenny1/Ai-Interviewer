# AI Interviewer 🤖
### AI-Powered Mock Interview Practice Application

Preparing for an interview can be challenging, especially when you don't have someone to practise with. That's why I built **AI Interviewer** – a web application that helps candidates practise interviews, answer questions, and understand where they can improve.

🚀 **[Try Live Demo](https://ai-interviewer-ycjgtvaba47v7cr7cqynaj.streamlit.app/)** | 💻 **[View Source Code](https://github.com/BilnaBenny1/Ai-Interviewer)**

---

## 📌 About the Project

AI Interviewer is a Python-based application that simulates an interview experience using AI.

Users can enter their details, select a job role, and upload their resume. Based on the resume and selected role, the application generates personalized interview questions.

Candidates can then practise using either an AI video interview or a text-based interview. Once the interview is completed, the application evaluates their answers and provides feedback to help them understand their performance.

The main idea behind this project is to make interview practice easier and help candidates prepare with more confidence.

## ✨ Features

**1. Resume Analysis**
- Upload your resume in PDF format.
- Extract relevant information from the resume.
- Generate interview questions based on your skills, projects, and selected job role.

**2. AI Video Interview**
- Practise interviews with an AI avatar.
- Answer questions using your microphone.
- Experience a more realistic interview environment.

**3. Text-Based Interview**
- Prefer typing instead of speaking? Choose text-based practice.
- Read the generated questions and submit your answers.
- Get AI-powered feedback on your responses.

**4. Interview Performance Evaluation**

After completing the interview, users receive:
- Overall interview score.
- Individual scores for each answer.
- Feedback on their responses.
- Areas where their answers could be improved.
- Missing skills identified from resume analysis.
- Suggestions for relevant projects.

**5. Simple User Interface**
- Built with Streamlit.
- Easy-to-follow interview workflow.
- Option to restart and practise another interview.

---

## 🛠️ Technologies Used

| Technology | How I Used It |
|---|---|
| Python | Main programming language |
| Streamlit | Building the web interface |
| Groq API | Generating interview questions and evaluating answers |
| Beyond Presence API | AI avatar and video interview integration |
| PyPDF | Extracting text from resumes |
| Python-dotenv | Managing environment variables |
| Requests | Making API requests |
| Git & GitHub | Version control and project hosting |
| Streamlit Cloud | Deploying the application |

---

## 🔄 How It Works

The application follows a simple interview process:

1. **Enter Details:** Provide your name and select the job role.
2. **Upload Resume:** Upload your resume in PDF format.
3. **Resume Analysis:** The application extracts relevant information.
4. **Generate Questions:** AI creates personalized interview questions.
5. **Choose Interview Mode:** Select video or text-based practice.
6. **Answer Questions:** Complete the mock interview.
7. **Get Feedback:** AI evaluates your answers.
8. **View Results:** Check your score, feedback, and improvement suggestions.

---

## 📂 Project Structure

```text
Ai-Interviewer/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── ai_helpers.py
├── auth.py
├── avatar.py
├── landing.py
├── utils.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── PRD.md
```

### What Each File Does

- `app.py` – Main application file that brings everything together.
- `ai_helpers.py` – Handles AI-related tasks such as question generation and answer evaluation.
- `auth.py` – Manages user authentication.
- `avatar.py` – Handles AI avatar functionality.
- `landing.py` – Contains the landing page.
- `utils.py` – Contains reusable helper functions.
- `requirements.txt` – Lists the Python libraries needed to run the project.
- `.env.example` – Shows the environment variables required by the application.
- `PRD.md` – Contains the project requirements and specifications.

---

## ⚙️ Run the Project Locally

Want to run the application on your own computer? Follow these steps.

### 1. Clone the Repository

```bash
git clone https://github.com/BilnaBenny1/Ai-Interviewer.git
```

### 2. Open the Project Folder

```bash
cd Ai-Interviewer
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install the Required Libraries

```bash
pip install -r requirements.txt
```

### 5. Configure API Keys

Create a `.env` file using `.env.example` as a reference.

Add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key
BEY_API_KEY=your_beyond_presence_api_key
```

Replace the example values with your actual API keys.

**Important:** Never upload your `.env` file or API keys to GitHub.

### 6. Start the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

---

## 🌐 Live Application

The project is deployed using Streamlit Community Cloud.

👉 **[Click here to try AI Interviewer](https://ai-interviewer-ycjgtvaba47v7cr7cqynaj.streamlit.app/)**

---

## 🎯 Why I Built This Project

I wanted to build something that addresses a common problem faced by students and fresh graduates: getting enough interview practice before attending real interviews.

Through this project, I worked on integrating AI APIs, handling resume data, building an interactive application, and deploying a Python project online.

It also gave me practical experience in bringing different technologies together to build a working application.

---

## 👩‍💻 Developer

**Bilna Benny**

- GitHub: [BilnaBenny1](https://github.com/BilnaBenny1)
- Project: [AI Interviewer](https://github.com/BilnaBenny1/Ai-Interviewer)
- Live Demo: [Try the Application](https://ai-interviewer-ycjgtvaba47v7cr7cqynaj.streamlit.app/)

---

*Built with Python, Streamlit, and AI.*
