# 🧠 Mental Health Companion – AI-Powered Emotional Support Chatbot

## 📌 Project Overview

Mental Health Companion is an AI-powered web application developed using Python and Streamlit. It helps users express their emotions, understand their moods, and receive personalized self-care suggestions through an interactive AI chatbot.

The application uses Natural Language Processing (NLP) concepts and Groq AI to provide conversational emotional support and practical wellness suggestions.

## 🚀 Live Project Demo

**Try the application here:**

🔗 https://aictementalhealthcompanion.streamlit.app/

## ✨ Features

- **User Authentication:** User registration and login functionality.
- **AI Chatbot:** Interactive chatbot powered by Groq AI.
- **Mood Detection:** Identifies emotions such as stress, anxiety, sadness, loneliness, happiness, and neutral mood.
- **Personalized Self-Care Tips:** Provides suggestions based on users' emotional inputs.
- **Mood Analytics:** Tracks the number of mood entries during the session.
- **Personal Journal:** Allows users to write journal entries.
- **Motivational Quotes:** Displays positive and encouraging quotes.

## 🛠️ Technologies Used

- Python
- Streamlit
- Groq API
- GPT-OSS model through Groq
- Natural Language Processing (NLP)
- JSON
- Hashlib

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/samudralabindusree0101-lab/aicte_mental_health_companion.git
```

### 2. Navigate to the Project Folder

```bash
cd aicte_mental_health_companion
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API Key

Create a `.streamlit/secrets.toml` file and add your API key:

```toml
GROQ_API_KEY = "your_actual_groq_api_key"
```

**Note:** Never upload your API key or `secrets.toml` file to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

## 📂 Project Structure

```text
aicte_mental_health_companion/
│
├── app.py
├── requirements.txt
├── README.md
├── users.json
└── .streamlit/
    └── secrets.toml
```

## 🔄 How It Works

1. Users register or log in to the application.
2. Users share their feelings through the chatbot.
3. The application detects the user's mood based on keywords.
4. The AI chatbot generates a conversational response using Groq.
5. Personalized self-care suggestions are displayed.
6. Mood entries are tracked during the session.

## 🎯 Project Objective

The main objective of this project is to provide an accessible platform where users can express their emotions, identify their emotional state, and receive basic self-care suggestions through AI-powered conversations.

## 🔮 Future Enhancements

- Advanced sentiment analysis.
- Graphical mood tracking and visualization.
- Secure database integration.
- Personalized wellness recommendations.
- Improved user privacy and authentication.
- Persistent mood history and journal storage.

## ⚠️ Disclaimer

This application is designed for general emotional support and wellness purposes only. It is not a substitute for professional mental health care, diagnosis, or treatment.

## 👩‍💻 Developer

**Bindusree Samudrala**

- GitHub: https://github.com/samudralabindusree0101-lab
- Project Demo: https://aictementalhealthcompanion.streamlit.app/

---

⭐ If you find this project interesting, feel free to explore the repository!
