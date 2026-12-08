
# Mental Health Companion - Single File Streamlit App (Starter Full Version)
# Save as app.py and run: streamlit run app.py

import streamlit as st
import json, os, hashlib, random
from datetime import datetime
from groq import Groq

client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)
st.set_page_config(page_title="Mental Health Companion", page_icon="🧠")

DATA_FILE = "users.json"

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump({}, f)

def load_users():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(DATA_FILE, "w") as f:
        json.dump(users, f)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

users = load_users()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "history" not in st.session_state:
    st.session_state.history = []

if "moods" not in st.session_state:
    st.session_state.moods = []

st.sidebar.title("🧠 Mental Health Companion")

menu = st.sidebar.selectbox("Menu", ["Login", "Sign Up"])

if not st.session_state.logged_in:

    if menu == "Sign Up":
        st.title("Create Account")
        u = st.text_input("Username")
        p = st.text_input("Password", type="password")

        if st.button("Register"):
            if u in users:
                st.error("User already exists")
            else:
                users[u] = hash_password(p)
                save_users(users)
                st.success("Account created")

    if menu == "Login":
        st.title("Login")
        u = st.text_input("Username")
        p = st.text_input("Password", type="password")

        if st.button("Login"):
            if u in users and users[u] == hash_password(p):
                st.session_state.logged_in = True
                st.session_state.username = u
                st.rerun()
            else:
                st.error("Invalid credentials")

    st.stop()

st.title("🧠 Mental Health Companion")
st.write(f"Welcome {st.session_state.username}")

quotes = [
    "You are stronger than you think.",
    "Small progress is still progress.",
    "Every day is a fresh start."
]
st.sidebar.info(random.choice(quotes))


def get_personalized_tips(text):
    if text is None:
        return ["💧 Drink water", "🚶 Take a short walk"]
    text = text.lower()

    tips = []

    # Exam stress
    if any(word in text for word in
           ["exam", "tests", "assignment", "study"]):

        tips.extend([
            "📚 Create a study schedule.",
            "⏰ Use the Pomodoro technique (25 min study + 5 min break).",
            "😴 Sleep at least 7 hours.",
            "🚶 Take short walks between study sessions."
        ])

    # Anxiety
    elif any(word in text for word in
             ["anxiety", "anxious", "worried", "fear"]):

        tips.extend([
            "🌬️ Try deep breathing for 5 minutes.",
            "🚶 Go for a walk outdoors.",
            "📝 Write down what's worrying you.",
            "🎵 Listen to calming music."
        ])

    # Sadness
    elif any(word in text for word in
             ["sad", "depressed", "upset", "crying"]):

        tips.extend([
            "☀️ Spend some time in sunlight.",
            "📞 Talk with a trusted friend.",
            "🎵 Listen to uplifting music.",
            "📔 Write your feelings in a journal."
        ])

    # Loneliness
    elif any(word in text for word in
             ["lonely", "alone", "isolated"]):

        tips.extend([
            "📞 Call a friend or family member.",
            "👥 Join a club or community.",
            "☕ Meet someone for a casual chat.",
            "🎯 Engage in a hobby you enjoy."
        ])

    # Relationship issues
    elif any(word in text for word in
             ["breakup", "relationship", "girlfriend", "boyfriend"]):

        tips.extend([
            "💙 Give yourself time to heal.",
            "📝 Express your emotions through journaling.",
            "🏃 Exercise to release stress.",
            "👨‍👩‍👧 Spend time with supportive people."
        ])

    # Family issues
    elif any(word in text for word in
             ["family", "parents", "mother", "father"]):

        tips.extend([
            "🗣️ Communicate calmly if possible.",
            "🚶 Take breaks when emotions become intense.",
            "📔 Write down your thoughts.",
            "🤝 Seek support from someone you trust."
        ])

    # Career stress
    elif any(word in text for word in
             ["job", "career", "placement", "interview"]):

        tips.extend([
            "📋 Focus on one step at a time.",
            "💻 Practice interview questions.",
            "📚 Improve one skill daily.",
            "🏃 Exercise to reduce stress."
        ])

    else:

        tips.extend([
            "💧 Drink some water.",
            "🚶 Go for a short walk.",
            "🌿 Practice mindfulness.",
            "😴 Ensure proper rest."
        ])

    return tips

def detect_mood(text):
    text = text.lower()

    if any(x in text for x in ["stress","exam","pressure"]):
        return "Stress 😫"
    if any(x in text for x in ["anxiety","anxious","worried"]):
        return "Anxiety 😟"
    if any(x in text for x in ["sad","upset","depressed"]):
        return "Sad 😔"
    if any(x in text for x in ["lonely","alone"]):
        return "Lonely 😔"
    if any(x in text for x in ["happy","great","excited"]):
        return "Happy 😊"
    return "Neutral 😐"

# def coping_tips(mood):

#     tips = {

#         "Stress 😫": [
#             "Take a 10-minute walk.",
#             "Break tasks into smaller goals.",
#             "Practice deep breathing.",
#             "Study in focused sessions."
#         ],

#         "Anxiety 😟": [
#             "Try box breathing.",
#             "Focus on what you can control.",
#             "Go outside for fresh air.",
#             "Reduce screen time."
#         ],

#         "Sad 😔": [
#             "Talk with a friend.",
#             "Listen to calming music.",
#             "Write in a journal.",
#             "Spend time outdoors."
#         ],

#         "Lonely 😔": [
#             "Call a family member.",
#             "Join a club or community.",
#             "Meet friends.",
#             "Participate in hobbies."
#         ],

#         "Happy 😊": [
#             "Celebrate your achievement.",
#             "Share positivity with others."
#         ]
#     }

#     return tips.get(
#         mood,
#         ["Stay hydrated and take a short break."]
#     )

journal = st.sidebar.text_area("Journal")
if st.sidebar.button("Save Journal"):
    st.sidebar.success("Journal saved for this session.")

for msg in st.session_state.history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("How are you feeling today?")

if user_input:

    mood = detect_mood(user_input)

    st.session_state.moods.append(mood)

    st.session_state.history.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    SYSTEM_PROMPT = f"""
    You are a compassionate Mental Health Companion AI.

    Detected Mood: {mood}

    Your responsibilities:

    - Understand the user's emotions.
    - Ask why they feel this way.
    - Ask follow-up questions.
    - Remember previous messages.
    - Give emotional support.
    - Give practical solutions.
    - Suggest:
        * Walking
        * Exercise
        * Meditation
        * Deep breathing
        * Journaling
        * Talking to friends
        * Going outdoors

    Examples:

    User: I am stressed

    Assistant:
    "I'm sorry you're feeling stressed.
    Can you tell me what is causing the stress?
    Is it exams, work, family, or something else?"

    User: I feel lonely

    Assistant:
    "That sounds difficult.
    Have there been any recent changes in your life?
    Would you like to talk about what's making you feel lonely?"

    Never repeat the same answer.
    Be conversational.
    """

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    for msg in st.session_state.history:
        messages.append(msg)

    try:

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.9,
            max_tokens=500
        )

        ai_response = response.choices[0].message.content

    except Exception as e:

        ai_response = f"Error: {e}"

    st.session_state.history.append({
        "role": "assistant",
        "content": ai_response
    })

    with st.chat_message("assistant"):
        st.write(ai_response)

    st.subheader("🌿 Self-Care Suggestions")

tips = get_personalized_tips(user_input)

for tip in tips:
    st.write("✅", tip)

st.subheader("Mood Analytics")
st.write("Total mood entries:", len(st.session_state.moods))

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()
