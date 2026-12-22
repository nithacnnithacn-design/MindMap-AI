import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from reportlab.pdfgen import canvas
from io import BytesIO


# Page configuration
st.set_page_config(
    page_title="MindMap AI | AI Learning Assistant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)
# Custom Dashboard Styling
st.markdown("""
<style>
.stApp {
    background-color: #F5F8FF;
}

[data-testid="stSidebar"] {
    background-color: #EAF1FF;
}

h1, h2, h3 {
    color: #173B70;
}

.stButton > button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 8px 18px;
}

.stButton > button:hover {
    background-color: #1746A2;
    color: white;
}
.stButton > button:hover {
    background-color: #1746A2;
    color: white;
}

/* Paste the new card styling here */
[data-testid="stMetric"],
[data-testid="stExpander"] {
    background-color: white;
    border-radius: 14px;
    padding: 15px;
    box-shadow: 0 2px 10px rgba(30, 64, 175, 0.08);
    border: 1px solid #E2E8F0;
}
p, label, .stMarkdown {
    color: #334155;
    line-height: 1.6;
}

.stCaption {
    color: #64748B;
}
</style>

""", unsafe_allow_html=True)

# Dashboard title
st.sidebar.header("Navigation")

selected_page = st.sidebar.radio(
    "Go to",
    [
        "Home",
        "AI Study Assistant",
        "Smart Study Planner",
        "Learning Progress",
        "Study Analytics",
        "Practice Quiz",
        "Study Notes",
        "Revision Reminders",
        "Subject Library",
        "Study Goals",
        "Dashboard Settings"
    ]
)

# Sample student data
data = {
    "Subject": ["Python", "AI", "Mathematics", "Cloud Computing"],
    "Hours": [5, 3, 4, 2]
}

df = pd.DataFrame(data)

# Dashboard metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Subjects", "4")
col2.metric("Study Hours", "14")
col3.metric("Learning Status", "Active")

# Study progress chart
st.subheader("📊 Your Study Overview")

fig = px.bar(
    df,
    x="Subject",
    y="Hours",
    title="Study Hours by Subject"
)

st.plotly_chart(fig, width="stretch", key="visual_mindmap_chart")



# NEW CODE
st.divider()

st.header("📚 Manage Your Subjects")

subject = st.text_input("Enter your subject")
topic = st.text_input("Enter a topic you want to learn")

if st.button("Add Subject"):
    if subject and topic:
        st.session_state.topics.append({
            "Subject": subject,
            "Topic": topic
        })
        st.success(f"Added {topic} under {subject}!")
    else:
        st.warning("Please enter both subject and topic.")
        # Display Added Topics
st.subheader("📝 Your Added Topics")

if "topics" not in st.session_state:
    st.session_state.topics = []

if st.session_state.topics:
    topics_df = pd.DataFrame(st.session_state.topics)
    st.dataframe(topics_df, width="stretch")
else:
    st.info("No topics added yet. Start by adding a subject and topic!")
st.title("🧠 MindMap AI")
st.subheader("Your Personal AI Learning Assistant")

st.write("Organize your learning. Visualize your progress.")

st.markdown("""
<div style="
    background: linear-gradient(135deg, #2563EB, #60A5FA);
    padding: 25px;
    border-radius: 15px;
    color: white;
    margin: 20px 0;
">
    <h2 style="color: white;">Welcome to Your Learning Space! 👋</h2>
    <p style="color: white;">
        Learn smarter, track your progress, and achieve your study goals.
    </p>
</div>
""", unsafe_allow_html=True)
st.sidebar.title("🧠 MindMap AI")
st.sidebar.subheader("Your Personal AI Learning Assistant")
    # Study Progress Tracker

st.divider()

st.header("📈 Study Progress Tracker")

progress_subject = st.selectbox(
    "Choose a subject",
    ["Python", "Artificial Intelligence", "Mathematics", "Cloud Computing"]
)

progress_value = st.slider(
    "How much have you completed?",
    min_value=0,
    max_value=100,
    value=0,
    format="%d%%"
)

if st.button("Update Progress"):
    st.session_state[f"{progress_subject}_progress"] = progress_value
    st.success(f"{progress_subject} progress updated!")

if f"{progress_subject}_progress" in st.session_state:
    st.write(f"Progress in {progress_subject}")
    st.progress(st.session_state[f"{progress_subject}_progress"])
    st.write(f"{st.session_state[f'{progress_subject}_progress']}% completed")

    # AI Mind Map Generator

st.divider()

st.header("🧠 AI Mind Map Generator")

mindmap_topic = st.text_input(
    "Enter a topic to generate a mind map"
)

if st.button("Generate Mind Map"):
    if mindmap_topic:
        st.subheader(f"Mind Map: {mindmap_topic}")

        st.markdown(f"""
        ### 📌 {mindmap_topic}

        - Introduction
        - Important Concepts
        - Types and Categories
        - Applications
        - Advantages
        - Real-World Examples
        """)
    else:
        st.warning("Please enter a topic first.")

        # AI Mind Map Generator

# Visual Mind Map

# Visual Mind Map

st.divider()
st.header("🌈 Visual Mind Map")

visual_topic = st.text_input(
    "Enter a topic for your visual mind map",
    key="visual_topic"
)

if st.button("Create Visual Mind Map"):

    topic_concepts = {
        "machine learning": [
            "Supervised Learning", "Unsupervised Learning",
            "Reinforcement Learning", "Classification",
            "Clustering", "Predictions"
        ],
        "python": [
            "Variables", "Data Types", "Loops",
            "Functions", "Lists", "Dictionaries"
        ],
        "artificial intelligence": [
            "Machine Learning", "Deep Learning",
            "Neural Networks", "NLP",
            "Computer Vision", "Robotics"
        ],
        "cloud computing": [
            "Cloud Storage", "Virtual Machines",
            "SaaS", "PaaS", "IaaS", "Security"
        ],
        "cybersecurity": [
            "Network Security", "Encryption",
            "Firewalls", "Malware Awareness",
            "Authentication", "Data Protection"
        ],
        "mathematics": [
            "Algebra", "Statistics", "Probability",
            "Calculus", "Matrices", "Functions"
        ]
    }

    if visual_topic.strip():
        concepts = topic_concepts.get(
            visual_topic.strip().lower(),
            ["Introduction", "Key Concepts", "Types",
             "Applications", "Advantages", "Examples"]
        )

        labels = [visual_topic.strip()] + concepts

        x = [0, -1, 1, 0, -1.5, 1.5, 0]
        y = [0, 1, 1, -1, 2, 2, -2]

        fig = go.Figure()

        for i in range(1, len(labels)):
            fig.add_trace(go.Scatter(
                x=[x[0], x[i]],
                y=[y[0], y[i]],
                mode="lines",
                line=dict(color="#93C5FD", width=3),
                showlegend=False
            ))

        fig.add_trace(go.Scatter(
            x=x,
            y=y,
            mode="markers+text",
            text=labels,
            textposition="bottom center",
            marker=dict(
                size=[55, 40, 40, 40, 32, 32, 32],
                color=["#2563EB", "#7C3AED", "#0D9488",
                       "#F59E0B", "#EC4899", "#6366F1", "#14B8A6"],
                line=dict(width=2, color="white")
            ),
            showlegend=False
        ))

        fig.update_layout(
            title=f"{visual_topic} Mind Map",
            showlegend=False,
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            plot_bgcolor="white",
            height=600
        )

        st.plotly_chart(
            fig,
            width="stretch",
            key="visual_mindmap_chart_2"
        )

        if "mindmap_history" not in st.session_state:
            st.session_state.mindmap_history = []

        st.session_state.mindmap_history.append(visual_topic.strip())

    else:
        st.warning("Please enter a topic first.")
    # Mind Map History

st.divider()
st.header("📚 Mind Map History")

if "mindmap_history" not in st.session_state:
    st.session_state.mindmap_history = []

if st.session_state.mindmap_history:
    for item in st.session_state.mindmap_history:
        st.write("🧠", item)
else:
    st.info("No mind maps generated yet.")

    # ----------------------------------
# AI STUDY ASSISTANT
# ----------------------------------

if selected_page == "AI Study Assistant":

    st.divider()
    st.header("📚 AI Study Assistant")

    st.write("Enter a topic to get simple study notes and subtopics.")

    study_topic = st.text_input(
        "Enter your study topic",
        placeholder="Example: Artificial Intelligence"
    )

    if st.button("Generate Study Notes"):
        if study_topic.strip():

            st.subheader(f"Study Notes: {study_topic}")

            st.write("### Key learning points")
            st.write(f"1. Understand the basic meaning of {study_topic}.")
            st.write("2. Learn its important concepts and applications.")
            st.write(f"3. Study real-world examples of {study_topic}.")

            st.success("Your study notes are ready!")

        else:
            st.warning("Please enter a topic first.")


# SMART STUDY PLANNER
# ----------------------------------

if selected_page == "Smart Study Planner":

    st.divider()
    st.header("📅 Smart Study Planner")

    st.write("Create a simple study schedule for your day.")

    subject = st.text_input(
        "Enter your subject",
        placeholder="Example: Python"
    )

    study_hours = st.number_input(
        "How many hours can you study?",
        min_value=1,
        max_value=12,
        value=2
    )

    if st.button("Create Study Plan"):
        if subject.strip():
            st.subheader(f"Your Study Plan: {subject}")

            st.write(f"Total study time: {study_hours} hours")

            st.success("Your study plan is ready!")

            for hour in range(study_hours):
                st.write(
                    f"📚 Hour {hour + 1}: "
                    f"Study {subject} - Topic {hour + 1}"
                )
        else:
            st.warning("Please enter a subject first.")
        # Smart Study Planner
st.divider()

st.header("📅 Smart Study Planner")

st.write("Create a simple study schedule for your day.")

subject = st.text_input(
    "Enter your subject",
    placeholder="Example: Python",
    key="smart_planner_subject"
)

study_hours = st.number_input(
    "How many hours can you study?",
    min_value=1,
    max_value=12,
    value=2,
    key="smart_planner_hours"
)

if st.button("Create Study Plan"):
    if subject.strip():
        st.subheader(f"Your Study Plan: {subject}")

        st.write(f"Total study time: {study_hours} hours")

        st.success("Your study plan is ready!")

        for hour in range(study_hours):
            st.write(
                f"📚 Hour {hour + 1}: "
                f"Study {subject} - Topic {hour + 1}"
            )
    else:
        st.warning("Please enter a subject first.")

        # LEARNING PROGRESS TRACKER
# ----------------------------------

if selected_page == "Learning Progress":

    st.divider()
    st.header("📊 Learning Progress Tracker")

    progress_topic = st.text_input(
        "Enter your learning topic",
        placeholder="Example: Python Programming",
        key="progress_topic_sidebar"
    )

    progress_value = st.slider(
        "How much have you completed?",
        min_value=0,
        max_value=100,
        value=0,
        key="progress_value_sidebar"
    )

    if st.button("Update My Progress", key="update_progress_sidebar"):
        if progress_topic.strip():
            st.subheader(f"Progress: {progress_topic}")

            st.progress(progress_value / 100)

            st.write(f"Completion: {progress_value}%")

            if progress_value == 100:
                st.success("Congratulations! Topic completed!")
            else:
                st.info("Keep learning. You're making progress!")
        else:
            st.warning("Please enter a learning topic.")


        # STUDY ANALYTICS DASHBOARD
# ----------------------------------
st.divider()

st.header("📈 Study Analytics Dashboard")

st.write("Track your daily study activity.")

daily_hours = st.number_input(
    "Enter your study hours today",
    min_value=0.0,
    max_value=24.0,
    value=2.0,
    step=0.5
)

completed_topics = st.number_input(
    "Number of topics completed",
    min_value=0,
    max_value=50,
    value=1
)

if st.button("View My Analytics"):
    st.metric("Study Hours Today", f"{daily_hours} hrs")
    st.metric("Topics Completed", completed_topics)

    st.success("Your study analytics are ready!")

    # Quiz Generator
st.divider()

st.header("🧠 Practice Quiz Generator")

st.write("Test your knowledge with a simple Python quiz.")

questions = [
    {
        "question": "What does AI stand for?",
        "options": [
            "Artificial Intelligence",
            "Automatic Internet",
            "Advanced Information"
        ],
        "answer": "Artificial Intelligence"
    },
    {
        "question": "Which language is popular for AI?",
        "options": ["Python", "HTML", "CSS"],
        "answer": "Python"
    },
    {
        "question": "What is machine learning?",
        "options": [
            "A type of computer hardware",
            "A way computers learn from data",
            "A web browser"
        ],
        "answer": "A way computers learn from data"
    }
]

answers = []

for i, q in enumerate(questions):
    st.write(f"*Q{i+1}. {q['question']}*")

    selected = st.radio(
        "Choose your answer:",
        q["options"],
        key=f"quiz_question_{i}"
    )

    answers.append(selected)

if st.button("Submit Quiz"):
    score = 0

    for i, q in enumerate(questions):
        if answers[i] == q["answer"]:
            score += 1

    st.success(f"Your score: {score}/{len(questions)}")

    if score == len(questions):
        st.balloons()
        st.success("Excellent work!")
    else:
        st.info("Keep practising. You can improve!")
    # PDF Study Notes Generator
st.divider()

st.header("📄 Downloadable Study Notes")

st.write("Create and download your study notes as a PDF.")

pdf_topic = st.text_input(
    "Enter topic for PDF notes",
    placeholder="Example: Machine Learning",
    key="pdf_topic_input"
)

if st.button("Generate PDF Notes"):
    if pdf_topic.strip():

        buffer = BytesIO()
        pdf = canvas.Canvas(buffer)

        pdf.setTitle("MindMap AI Study Notes")

        pdf.setFont("Helvetica-Bold", 18)
        pdf.drawString(50, 800, "MindMap AI - Study Notes")

        pdf.setFont("Helvetica-Bold", 14)
        pdf.drawString(50, 750, f"Topic: {pdf_topic}")

        pdf.setFont("Helvetica", 11)
        pdf.drawString(50, 710, "Key Learning Points:")

        notes = [
            f"1. Understand the meaning of {pdf_topic}.",
            f"2. Learn its important concepts.",
            f"3. Explore its applications.",
            f"4. Study real-world examples.",
            f"5. Revise the topic regularly."
        ]

        y = 680

        for note in notes:
            pdf.drawString(50, y, note)
            y -= 30

        pdf.save()

        st.download_button(
            label="Download Your PDF",
            data=buffer.getvalue(),
            file_name="MindMap_AI_Study_Notes.pdf",
            mime="application/pdf"
        )

    else:
        st.warning("Please enter a topic first.")

        # Revision Reminder System
st.divider()

st.header("⏰ Revision Reminder System")

st.write("Organise your upcoming revision sessions.")

revision_topic = st.text_input(
    "Topic to revise",
    placeholder="Example: Python Functions",
    key="revision_topic"
)

revision_date = st.date_input("Select revision date")

revision_priority = st.selectbox(
    "Select priority",
    ["High", "Medium", "Low"]
)

if st.button("Save Revision Reminder"):
    if revision_topic.strip():
        st.success("Revision reminder created!")

        st.write("### Your Revision Schedule")
        st.write(f"📚 Topic: {revision_topic}")
        st.write(f"📅 Date: {revision_date}")
        st.write(f"⭐ Priority: {revision_priority}")
    else:
        st.warning("Please enter a topic.")

        # Subject and Topic Library
st.divider()

st.header("📚 Subject & Topic Library")

if "subject_library" not in st.session_state:
    st.session_state.subject_library = {}

subject_name = st.text_input(
    "Enter subject name",
    placeholder="Example: Python",
    key="library_subject"
)

topic_name = st.text_input(
    "Enter topic name",
    placeholder="Example: Functions",
    key="library_topic"
)

if st.button("Add Subject and Topic"):
    if subject_name.strip() and topic_name.strip():
        if subject_name not in st.session_state.subject_library:
            st.session_state.subject_library[subject_name] = []

        st.session_state.subject_library[subject_name].append(
            topic_name
        )

        st.success("Topic added successfully!")
    else:
        st.warning("Please enter both subject and topic.")

st.subheader("Your Learning Library")

for subject, topics in st.session_state.subject_library.items():
    with st.expander(subject):
        for topic in topics:
            st.write(f"📌 {topic}")

            # Study Goals and Daily Streaks
st.divider()

st.header("🔥 Study Goals & Daily Streaks")

st.write("Set your daily learning goal.")

daily_goal = st.number_input(
    "Daily study goal (hours)",
    min_value=1,
    max_value=12,
    value=3,
    key="daily_study_goal"
)

hours_completed = st.number_input(
    "Hours studied today",
    min_value=0.0,
    max_value=24.0,
    value=0.0,
    step=0.5,
    key="hours_studied_today"
)

if st.button("Check My Daily Goal"):
    st.progress(
        min(hours_completed / daily_goal, 1.0)
    )

    if hours_completed >= daily_goal:
        st.success("🎉 Daily study goal achieved!")
    else:
        st.info(
            f"Keep going! You have "
            f"{daily_goal - hours_completed:.1f} hours left."
        )

        # Dashboard Customisation
st.divider()

st.header("🎨 Personalise Your Dashboard")

student_name = st.text_input(
    "Enter your name",
    placeholder="Example: Student",
    key="dashboard_student_name"
)

accent_colour = st.selectbox(
    "Choose your favourite accent colour",
    ["Blue", "Purple", "Green", "Orange"],
    key="dashboard_accent_colour"
)

if st.button("Save Dashboard Preferences"):
    if student_name.strip():
        st.success(
            f"Welcome to MindMap AI, {student_name}!"
        )

        st.write(f"Your selected theme: {accent_colour}")

    else:
        st.warning("Please enter your name.")

        # PRACTICE QUIZ

if selected_page == "Practice Quiz":

    st.header("📝 Practice Quiz")
    st.write("Test your knowledge with a quick quiz!")

    questions = [
        {
            "question": "1. What does AI stand for?",
            "options": [
                "Artificial Intelligence",
                "Automatic Internet",
                "Advanced Information"
            ],
            "answer": "Artificial Intelligence"
        },
        {
            "question": "2. Which language is popular in AI and ML?",
            "options": ["HTML", "Python", "CSS"],
            "answer": "Python"
        },
        {
            "question": "3. What is the full form of ML?",
            "options": [
                "Machine Learning",
                "Modern Language",
                "Main Logic"
            ],
            "answer": "Machine Learning"
        }
    ]

    user_answers = {}

    for i, q in enumerate(questions):
        st.subheader(q["question"])

        user_answers[i] = st.radio(
            "Choose your answer:",
            q["options"],
            key=f"mindmap_practice_quiz_question_{i}"
        )

    if st.button("Submit Quiz", key="submit_practice_quiz"):

        score = 0

        for i, q in enumerate(questions):
            if user_answers[i] == q["answer"]:
                score += 1

        st.success(f"Your Score: {score}/3")

        if score == 3:
            st.balloons()
            st.success("Excellent work!")

        elif score == 2:
            st.info("Good job! Keep practising.")

        else:
            st.info("Keep learning. You can improve!")

            # Footer
st.divider()

st.markdown("""
<div style="text-align: center; padding: 15px; color: #64748B;">
    <h4 style="color: #173B70;">🧠 MindMap AI</h4>
    <p>Your Personal AI Learning Assistant</p>
    <p>Learn • Plan • Track • Grow 🚀</p>
    <small>Developed as a BCA AIML Project | 2026</small>
</div>
""", unsafe_allow_html=True)

