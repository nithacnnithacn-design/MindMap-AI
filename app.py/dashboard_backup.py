import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="MindMap AI",
    page_icon="🧠",
    layout="wide"
)

# Dashboard title
st.title("🧠 MindMap AI")
st.subheader("Your Personal AI Learning Assistant")

st.write("Organize your learning. Visualize your progress.")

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