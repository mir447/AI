import streamlit as st
from streamlit_lottie import st_lottie
import requests
from app.chatbot import chatbot_response


from app.profile_saver import save_student_profile
import random
import streamlit as st
print(st.__file__)


st.set_page_config(page_title="AI Career Predictor+", layout="centered")

# You can now continue writing your UI and logic below this point


st.markdown("""
<style>
    body {
        background-color: #f0f8ff;
    }
    .suggestion {
        background-color: #e6ffe6;
        padding: 10px;
        border-radius: 8px;
        margin-bottom: 10px;
        font-weight: bold;
        color: #2e7d32;
    }
</style>
""", unsafe_allow_html=True)

# Title with custom color
st.markdown(
    "<h1 style='text-align: center; color: #4CAF50;'>AI Career Predictor <br>"
    "<span style='font-size: 20px; color: #555;'>with Stream Recommendation & Career Guidance</span></h1>",
    unsafe_allow_html=True
)

# Load Lottie animation helper
def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

lottie_ai = load_lottieurl("https://assets3.lottiefiles.com/packages/lf20_yr6zz3wv.json")
st_lottie(lottie_ai, height=200, key="ai_animation")

tab1, tab2 = st.tabs(["Career Predictor", "Chat with Bot"])

def suggest_stream(interests):
    """Suggest stream based on interests for 10th Grade students."""
    science_keywords = {"Coding", "Mathematics", "Science", "AI/ML", "Healthcare"}
    commerce_keywords = {"Business", "Economics", "Leadership"}
    arts_keywords = {"Writing", "Design", "Helping People", "Arts", "Gaming"}

    science_score = len(science_keywords.intersection(interests))
    commerce_score = len(commerce_keywords.intersection(interests))
    arts_score = len(arts_keywords.intersection(interests))

    scores = {"Science (Maths)": science_score, "Commerce": commerce_score, "Arts": arts_score}
    max_score = max(scores.values())

    # If no strong interest found, suggest balanced stream
    if max_score == 0:
        return "General Stream (You might want to explore all options)"

    # If tie between scores, suggest multiple streams
    recommended_streams = [k for k, v in scores.items() if v == max_score]
    return ", ".join(recommended_streams)

with tab1:
    st.header("Career Prediction Form")

    name = st.text_input("Enter your name")

    education_level = st.selectbox(
        "Your highest completed education level",
        [
            "Select education level",
            "10th Grade",
            "Intermediate (12th)",
            "Diploma",
            "Undergraduate",
            "Postgraduate",
            "Other"
        ]
    )

    stream = None
    stream_recommendation = None

    interests = st.multiselect(
        "Select your interests (choose one or more):",
        ["Coding", "Design", "Helping People", "Mathematics", "Science", "Business", "Gaming", "Writing", "AI/ML", "Healthcare"]
    )

    if education_level == "10th Grade":
        if len(interests) > 0:
            stream_recommendation = suggest_stream(set(interests))
            st.markdown(f"<div class='suggestion'>🎯 Based on your interests, we recommend you consider the following stream(s) for 11th/12th: <br><b>{stream_recommendation}</b></div>", unsafe_allow_html=True)
        else:
            st.info("Please select your interests to get stream recommendation for 11th/12th.")

    elif education_level == "Intermediate (12th)":
        stream = st.selectbox(
            "Select your stream",
            [
                "Select stream",
                "Mathematics",
                "Biology",
                "Commerce",
                "Arts",
                "Other"
            ]
        )

    fav_subject = st.selectbox(
        "Your favorite subject",
        ["Mathematics", "Biology", "Computer Science", "English", "Physics", "Economics", "Other"]
    )

    skill_coding = st.slider("Rate your coding skill", 1, 10, 5)
    skill_math = st.slider("Rate your mathematics skill", 1, 10, 5)
    skill_communication = st.slider("Rate your communication skill", 1, 10, 5)
    creativity = st.slider("Rate your creativity", 1, 10, 5)

    work_style = st.selectbox(
        "Preferred work style",
        ["Team-based", "Independent", "Flexible/Remote", "Structured/Office"]
    )

    career_goals = st.multiselect(
        "What are your career goals?",
        ["High salary", "Work-life balance", "Helping others", "Innovation", "Leadership", "Creativity", "Job security", "Continuous learning"]
    )

    if st.button("Predict Career"):
        if not name.strip():
            st.warning("Please enter your name.")
        elif education_level == "Select education level":
            st.warning("Please select your education level.")
        elif education_level == "10th Grade" and len(interests) == 0:
            st.warning("Please select your interests to get stream recommendation.")
        elif education_level == "Intermediate (12th)" and (stream is None or stream == "Select stream"):
            st.warning("Please select your stream.")
        else:
            suggestions = []

            # If 10th Grade, suggest based on stream recommendation or interests/skills
            if education_level == "10th Grade":
                if "Science (Maths)" in (stream_recommendation or "") or "Science" in interests or skill_math > 7:
                    suggestions.extend(["Engineering", "Data Scientist", "Doctor (if Biology interest)"])
                if "Commerce" in (stream_recommendation or "") or "Business" in interests:
                    suggestions.extend(["Business Analyst", "Accountant", "Entrepreneur"])
                if "Arts" in (stream_recommendation or "") or "Writing" in interests or creativity > 7:
                    suggestions.extend(["Content Writer", "Graphic Designer", "Psychologist"])

            else:
                # Regular suggestion logic for higher levels
                if "Coding" in interests or skill_coding > 7:
                    suggestions.append("Software Engineer")
                    suggestions.append("Data Scientist")
                    if "AI/ML" in interests:
                        suggestions.append("Machine Learning Engineer")

                if "Design" in interests or creativity > 7:
                    suggestions.append("UI/UX Designer")
                    suggestions.append("Graphic Designer")

                if "Helping People" in interests or "Healthcare" in interests:
                    suggestions.append("Psychologist")
                    suggestions.append("Doctor")
                    suggestions.append("Social Worker")

                if "Mathematics" in interests or skill_math > 7:
                    suggestions.append("Data Analyst")
                    suggestions.append("Statistician")
                    suggestions.append("Actuary")

                if "Business" in interests or "Leadership" in career_goals:
                    suggestions.append("Business Analyst")
                    suggestions.append("Product Manager")
                    suggestions.append("Entrepreneur")

                if "Writing" in interests or skill_communication > 7:
                    suggestions.append("Content Writer")
                    suggestions.append("Technical Writer")
                    suggestions.append("Journalist")

            if len(suggestions) == 0:
                suggestions.append("Explore different fields to find what excites you!")

            career_explanations = {
                "Software Engineer": "You enjoy solving problems with code and building real-world applications.",
                "Data Scientist": "You like working with data, finding patterns, and using statistics to make decisions.",
                "Machine Learning Engineer": "You’re excited about AI and want to build systems that learn automatically.",
                "UI/UX Designer": "You are creative and care about how people interact with technology.",
                "Graphic Designer": "You enjoy visual design and artistic expression.",
                "Psychologist": "You want to help people understand their thoughts and emotions.",
                "Doctor": "You’re passionate about saving lives and advancing medical science.",
                "Social Worker": "You want to support individuals and improve community well-being.",
                "Data Analyst": "You love analyzing data to find trends and insights.",
                "Statistician": "You are mathematically inclined and enjoy probability and modeling.",
                "Actuary": "You like math and want a high-paying, risk analysis-based job.",
                "Business Analyst": "You enjoy solving business problems using data and communication.",
                "Product Manager": "You like leading teams and building products that users love.",
                "Entrepreneur": "You want to create your own business and solve unique problems.",
                "Content Writer": "You love expressing ideas and stories through words.",
                "Technical Writer": "You can explain technical things in a simple and clear way.",
                "Journalist": "You want to uncover truths and report important stories.",
                "Engineering": "Build technology solutions and innovate in various engineering fields.",
                "Doctor (if Biology interest)": "A career in medicine to save lives and improve health.",
                "Accountant": "Manage financial records and help businesses with financial decisions.",
            }

            suggestions = list(set(suggestions))
            random.shuffle(suggestions)
            top_suggestions = suggestions[:5]

            st.success(f"{name}, based on your inputs, your top career suggestions are:")
            for c in top_suggestions:
                st.write(f"### {c}")
                st.write(f"🧠 **Why choose this career?** {career_explanations.get(c, 'A fulfilling and dynamic career path.')}")
                st.markdown("---")

            profile_data = {
                "education_level": education_level,
                "stream": stream or stream_recommendation,
                "interests": interests,
                "favorite_subject": fav_subject,
                "skills": {
                    "coding": skill_coding,
                    "math": skill_math,
                    "communication": skill_communication,
                    "creativity": creativity,
                },
                "work_style": work_style,
                "career_goals": career_goals
            }
            save_student_profile(name, profile_data, top_suggestions)

            st.info("Your profile and career suggestions have been saved!")

with tab2:
    st.header("Talk to CareerBot")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for message in st.session_state.chat_history:
        if message["role"] == "user":
            with st.chat_message("user"):
                st.markdown(message["content"])
        else:
            with st.chat_message("assistant"):
                st.markdown(message["content"])

    user_input = st.chat_input("Ask me about career paths, skills, or advice:")

    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        bot_response = chatbot_response(user_input)
        st.session_state.chat_history.append({"role": "assistant", "content": bot_response})