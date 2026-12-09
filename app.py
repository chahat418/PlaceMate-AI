
import streamlit as st
import pandas as pd
import joblib
from tests import show_tests

# -------------------------------
# 1. LOAD MACHINE LEARNING MODEL
# -------------------------------
model = joblib.load("model.pkl")

# -------------------------------
# 2. PAGE CONFIGURATION
# -------------------------------
st.set_page_config(
    page_title="PlaceMate AI",
    page_icon="🎓",
    layout="wide"
)

# -------------------------------
# 3. CUSTOM CSS
# -------------------------------
st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

.title {
    font-size: 38px;
    font-weight: bold;
    color: #183b65;
}

.subtitle {
    font-size: 17px;
    color: #64748b;
}

div.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    height: 45px;
    width: 100%;
    font-weight: 650;
}

/* SIDEBAR DESIGN */

[data-testid="stSidebar"] {
    background-color: #f8faff;
    border-right: 1px solid #e2e8f0;
}

[data-testid="stSidebar"] h1 {
    color: #183b65;
    font-weight: 750;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > div {
    gap: 10px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background-color: transparent;
    border: 1px solid transparent;
    border-radius: 12px;
    padding: 11px 14px;
    margin-bottom: 5px;
    transition: all 0.2s ease;
    cursor: pointer;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child {
    display: none;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #475569;
    font-size: 15px;
    font-weight: 600;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background-color: #eaf2ff;
    border-color: #dbeafe;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background-color: #dbeafe;
    border: 1px solid #bfdbfe;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p {
    color: #1d4ed8;
    font-weight: 750;
}

/* PLACEMENT PREDICTION FORM */

[data-testid="stForm"] {
    background-color: #ffffff;
    border: 1px solid #dbeafe;
    border-radius: 16px;
    padding: 24px;
}

/* BOLD AND HIGHLIGHTED FORM LABELS */

[data-testid="stForm"] [data-testid="stWidgetLabel"] p {
    font-size: 17px !important;
    font-weight: 750 !important;
    color: #183b65 !important;
}

/* BLUE SLIDER HANDLE AND TRACK */

[data-testid="stForm"] [data-testid="stSlider"] [role="slider"] {
    background-color: #2563eb !important;
}

[data-testid="stForm"] [data-testid="stSlider"] [data-baseweb="slider"] > div > div > div {
    background-color: #2563eb !important;
}

/* NUMBER INPUT */

[data-testid="stForm"] [data-testid="stNumberInput"] input {
    font-weight: 600;
}

/* SELECT BOX */

[data-testid="stForm"] [data-testid="stSelectbox"] {
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# -------------------------------
# 4. SESSION STATE
# -------------------------------
if "student_result" not in st.session_state:
    st.session_state.student_result = None


# -------------------------------
# 5. SIDEBAR NAVIGATION
# -------------------------------

if "page_navigation" not in st.session_state:
    st.session_state.page_navigation = "Home"


def go_to_prediction():
    st.session_state.page_navigation = "Placement Prediction"


st.sidebar.title("🎓 PlaceMate AI")
st.sidebar.caption("Student Placement Analytics")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Placement Prediction",
        "Analytics Dashboard",
        "Skill Gap Analysis",
        "Improvement Roadmap",
        "Test & Assessment"
    ],
    key="page_navigation"
)

st.sidebar.divider()

st.sidebar.info(
    "Your smart companion for placement preparation."
)


# -------------------------------
# 6. HOME PAGE
# -------------------------------

if page == "Home":

    st.markdown(
        '<div class="title">🎓 Welcome to PlaceMate AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Smart Student Placement Prediction and Career Readiness Platform</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.write("""
    PlaceMate AI is a machine learning-based platform
    designed to help students understand their placement
    prospects and identify areas for improvement.
    """)

    st.divider()

    st.subheader("What can you do with PlaceMate AI?")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 🎯 Placement Prediction")

        st.write(
            "Get an estimated placement prediction "
            "based on your academic and personal scores."
        )

        st.markdown("### 📊 Analytics Dashboard")

        st.write(
            "View your performance indicators "
            "and understand your strengths."
        )

    with col2:

        st.markdown("### 🔍 Skill Gap Analysis")

        st.write(
            "Identify the areas where you need "
            "to improve your performance."
        )

        st.markdown("### 🚀 Improvement Roadmap")

        st.write(
            "Get practical recommendations "
            "for your placement preparation."
        )

    st.divider()

    st.subheader("Start Your Placement Journey")

    st.write(
        "Enter your details and explore your "
        "placement readiness."
    )

    st.button(
        "Go to Placement Prediction",
        on_click=go_to_prediction
    )


# -------------------------------
# 7. PLACEMENT PREDICTION PAGE
# -------------------------------

elif page == "Placement Prediction":

    st.markdown(
        """
        <h1 style="color:#183b65; font-size:36px; font-weight:800;">
            🎯 Placement Prediction
        </h1>
        <p style="color:#64748b; font-size:16px;">
            Enter your academic and personal performance details
            to get your estimated placement result.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown(
        """
        <h3 style="color:#183b65; font-size:25px; font-weight:800;">
            👨‍🎓 Student Information
        </h3>
        """,
        unsafe_allow_html=True
    )

    with st.form("placement_form"):

        col1, col2 = st.columns(2)

        with col1:

            cgpa = st.number_input(
                "📚 CGPA",
                min_value=0.0,
                max_value=10.0,
                value=8.0,
                step=0.1
            )

            attendance = st.slider(
                "📅 Attendance Percentage",
                0, 100, 85
            )

            aptitude = st.slider(
                "🧠 Aptitude Score",
                0, 100, 70
            )

        with col2:

            communication = st.slider(
                "💬 Communication Skills",
                0, 100, 70
            )

            internship = st.selectbox(
                "💼 Internship Experience",
                ["Yes", "No"]
            )

        submit = st.form_submit_button(
            "Predict Placement",
            use_container_width=True
        )

    if submit:

        student = pd.DataFrame([{
            "cgpa": cgpa,
            "attendance": attendance,
            "aptitude_score": aptitude,
            "communication_score": communication,
            "internship": internship
        }])

        prediction = model.predict(student)

        probability = model.predict_proba(student)

        class_index = list(model.classes_).index(1)

        placement_probability = (
            probability[0][class_index] * 100
        )

        st.session_state.student_result = {
            "cgpa": cgpa,
            "attendance": attendance,
            "aptitude": aptitude,
            "communication": communication,
            "internship": internship,
            "prediction": int(prediction[0]),
            "probability": placement_probability
        }

    # DISPLAY STORED PREDICTION

    if st.session_state.student_result is not None:

        result = st.session_state.student_result

        st.divider()

        st.subheader("📊 Placement Prediction Result")

        col1, col2 = st.columns(2)

        with col1:

            if result["prediction"] == 1:
                st.success("Likely to be Placed")
            else:
                st.warning("Less Likely to be Placed")

        with col2:

            st.metric(
                "Estimated Placement Probability",
                f'{result["probability"]:.2f}%'
            )

        st.progress(
            int(round(result["probability"]))
        )

        st.info(
            "This is an experimental estimate based on "
            "the trained model, not a placement guarantee."
        )


# -------------------------------
# 8. ANALYTICS DASHBOARD
# -------------------------------

elif page == "Analytics Dashboard":

    result = st.session_state.student_result

    st.markdown("""
    <style>

    .dashboard-title {
        font-size: 34px;
        font-weight: 750;
        color: #172554;
        margin-bottom: 5px;
    }

    .dashboard-subtitle {
        color: #64748b;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .stat-card {
        background: linear-gradient(135deg, #ffffff, #eff6ff);
        border: 1px solid #dbeafe;
        border-radius: 16px;
        padding: 20px;
        min-height: 125px;
        box-shadow: 0 4px 14px rgba(30, 64, 175, 0.06);
    }

    .stat-label {
        color: #64748b;
        font-size: 14px;
        font-weight: 600;
    }

    .stat-value {
        color: #172554;
        font-size: 29px;
        font-weight: 750;
        margin-top: 12px;
    }

    .stat-icon {
        font-size: 22px;
    }

    .section-heading {
        color: #172554;
        font-size: 23px;
        font-weight: 700;
        margin-top: 15px;
        margin-bottom: 15px;
    }

    .insight-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 18px;
        min-height: 145px;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="dashboard-title">📊 Student Analytics Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashboard-subtitle">'
        'Track your academic performance and placement readiness.'
        '</div>',
        unsafe_allow_html=True
    )

    if result is None:

        st.info(
            "Complete your placement prediction to view analytics."
        )

        if st.button("Go to Placement Prediction"):
            go_to_prediction()

    else:

        # KPI CARDS

        st.markdown(
            '<div class="section-heading">Performance Overview</div>',
            unsafe_allow_html=True
        )

        c1, c2, c3, c4 = st.columns(4)

        cards = [
            (c1, "🎓", "CGPA", f'{result["cgpa"]}/10'),
            (c2, "📅", "Attendance", f'{result["attendance"]}%'),
            (c3, "🧠", "Aptitude Score", f'{result["aptitude"]}/100'),
            (c4, "💬", "Communication", f'{result["communication"]}/100')
        ]

        for col, icon, label, value in cards:

            with col:

                st.markdown(f"""
                <div class="stat-card">
                    <div class="stat-icon">{icon}</div>
                    <div class="stat-label">{label}</div>
                    <div class="stat-value">{value}</div>
                </div>
                """, unsafe_allow_html=True)

        st.write("")

        # PLACEMENT PROBABILITY

        st.markdown(
            '<div class="section-heading">🎯 Placement Readiness</div>',
            unsafe_allow_html=True
        )

        left, right = st.columns([2, 1])

        with left:

            st.markdown("**Estimated Placement Probability**")

            probability = result["probability"]

            st.progress(
                int(max(0, min(100, round(probability))))
            )

            st.markdown(
                f"<h2 style='color:#2563eb;'>{probability:.1f}%</h2>",
                unsafe_allow_html=True
            )

            st.caption(
                "Experimental model estimate. This is not a guarantee."
            )

        with right:

            if result["prediction"] == 1:
                st.success("Likely to be Placed")
            else:
                st.warning("Less Likely to be Placed")

            st.markdown("**Internship Experience**")

            st.write(
                "✅ Yes" if result["internship"] == "Yes"
                else "❌ Not yet"
            )

        st.divider()

        # PERFORMANCE CHART

        st.markdown(
            '<div class="section-heading">📈 Performance Analysis</div>',
            unsafe_allow_html=True
        )

        chart_data = pd.DataFrame({
            "Your Score": [
                result["aptitude"],
                result["communication"],
                result["attendance"]
            ],
            "Suggested Target": [70, 70, 75]
        }, index=[
            "Aptitude",
            "Communication",
            "Attendance"
        ])

        st.bar_chart(
            chart_data,
            height=320,
            color=["#2563eb", "#93c5fd"]
        )

        st.caption(
            "Suggested targets are guidance benchmarks, "
            "not official placement requirements."
        )

        st.divider()

        # STRENGTHS AND IMPROVEMENTS

        st.markdown(
            '<div class="section-heading">💡 Performance Insights</div>',
            unsafe_allow_html=True
        )

        strengths = []
        improvements = []

        if result["cgpa"] >= 7.5:
            strengths.append("Good academic performance")
        else:
            improvements.append("Academic performance")

        if result["aptitude"] >= 70:
            strengths.append("Good aptitude skills")
        else:
            improvements.append("Aptitude and reasoning")

        if result["communication"] >= 70:
            strengths.append("Good communication")
        else:
            improvements.append("Communication skills")

        if result["attendance"] >= 75:
            strengths.append("Good attendance")
        else:
            improvements.append("Class attendance")

        if result["internship"] == "Yes":
            strengths.append("Internship experience")
        else:
            improvements.append("Practical experience")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                '<div class="insight-card">'
                '<h4 style="color:#15803d;">🌟 Your Strengths</h4>',
                unsafe_allow_html=True
            )

            for item in strengths:
                st.write("✓ " + item)

            st.markdown("</div>", unsafe_allow_html=True)

        with col2:

            st.markdown(
                '<div class="insight-card">'
                '<h4 style="color:#d97706;">🚀 Areas to Improve</h4>',
                unsafe_allow_html=True
            )

            for item in improvements:
                st.write("• " + item)

            st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        st.caption(
            "PlaceMate AI | Student Placement Analytics"
        )


# -------------------------------
# 9. SKILL GAP ANALYSIS
# -------------------------------

elif page == "Skill Gap Analysis":

    st.markdown("""
    <style>

    .gap-title {
        font-size: 34px;
        font-weight: 750;
        color: #172554;
    }

    .gap-subtitle {
        color: #64748b;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .gap-card {
        background: linear-gradient(135deg, #ffffff, #eff6ff);
        border: 1px solid #dbeafe;
        border-radius: 15px;
        padding: 18px;
        min-height: 125px;
        box-shadow: 0 4px 14px rgba(30, 64, 175, 0.06);
    }

    .gap-label {
        color: #64748b;
        font-size: 14px;
        font-weight: 600;
    }

    .gap-value {
        color: #1e40af;
        font-size: 28px;
        font-weight: 750;
        margin-top: 12px;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="gap-title">🔍 Skill Gap Analysis</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="gap-subtitle">'
        'Understand your strengths, identify improvement areas '
        'and plan your placement preparation.'
        '</div>',
        unsafe_allow_html=True
    )

    result = st.session_state.student_result

    if result is None:

        st.info(
            "Complete your placement prediction first "
            "to unlock your skill gap analysis."
        )

        if st.button("Go to Placement Prediction"):
            go_to_prediction()

    else:

        # ANALYSIS DATA

        skill_data = {
            "Academic Performance": (
                result["cgpa"] * 10, 75
            ),
            "Aptitude & Reasoning": (
                result["aptitude"], 70
            ),
            "Communication Skills": (
                result["communication"], 70
            ),
            "Attendance": (
                result["attendance"], 75
            )
        }

        # OVERVIEW CARDS

        st.subheader("📊 Your Skill Overview")

        scores = list(skill_data.values())

        average_score = sum(
            score for score, target in scores
        ) / len(scores)

        strong_count = sum(
            1 for score, target in scores
            if score >= target
        )

        improvement_count = len(scores) - strong_count

        c1, c2, c3 = st.columns(3)

        cards = [
            (c1, "📈", "Average Performance",
             f"{average_score:.1f}%"),
            (c2, "🌟", "Strong Areas",
             str(strong_count)),
            (c3, "🎯", "Areas to Improve",
             str(improvement_count))
        ]

        for col, icon, label, value in cards:

            with col:

                st.markdown(f"""
                <div class="gap-card">
                    <div>{icon} <span class="gap-label">{label}</span></div>
                    <div class="gap-value">{value}</div>
                </div>
                """, unsafe_allow_html=True)

        st.divider()

        # INDIVIDUAL SKILL ANALYSIS

        st.subheader("🎯 Individual Skill Assessment")

        for skill, values in skill_data.items():

            score, target = values

            col1, col2 = st.columns([3, 1])

            with col1:

                st.markdown(f"**{skill}**")

                st.progress(
                    int(max(0, min(100, score)))
                )

            with col2:

                st.metric(
                    "Your Score",
                    f"{score:.1f}%"
                )

            if score >= target:

                st.success(
                    f"Good performance! Suggested target: {target}%"
                )

            else:

                st.warning(
                    f"Needs improvement. Suggested target: {target}%"
                )

        st.divider()

        # SKILL COMPARISON CHART

        st.subheader("📊 Your Score vs Suggested Target")

        comparison = pd.DataFrame(
            {
                "Your Score": [
                    values[0] for values in skill_data.values()
                ],
                "Suggested Target": [
                    values[1] for values in skill_data.values()
                ]
            },
            index=list(skill_data.keys())
        )

        st.bar_chart(
            comparison,
            height=350,
            color=["#2563eb", "#93c5fd"]
        )

        st.caption(
            "Targets are guidance benchmarks, not official "
            "company selection criteria."
        )

        st.divider()

        # STRENGTHS AND WEAKNESSES

        st.subheader("💡 Your Personal Insights")

        strengths = []
        weaknesses = []

        for skill, values in skill_data.items():

            score, target = values

            if score >= target:
                strengths.append(skill)
            else:
                weaknesses.append(skill)

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### 🌟 Your Strengths")

            if strengths:

                for skill in strengths:
                    st.success("✓ " + skill)

            else:

                st.info(
                    "Keep practising to develop your strengths."
                )

        with col2:

            st.markdown("### 🚀 Improvement Areas")

            if weaknesses:

                for skill in weaknesses:
                    st.warning("• " + skill)

            else:

                st.success(
                    "All assessed areas meet their suggested targets!"
                )

        st.divider()

        # PERSONALIZED ACTION PLAN

        st.subheader("🧭 Recommended Action Plan")

        recommendations = {
            "Academic Performance":
                "Revise core subjects and maintain a consistent study schedule.",

            "Aptitude & Reasoning":
                "Practise quantitative aptitude, logical reasoning and coding problems.",

            "Communication Skills":
                "Practise spoken English, group discussions and mock interviews.",

            "Attendance":
                "Maintain regular attendance and participate in classroom activities."
        }

        if weaknesses:

            for index, skill in enumerate(weaknesses, start=1):

                st.markdown(f"**Priority {index}: {skill}**")

                st.write(recommendations[skill])

        else:

            st.success(
                "Excellent progress! Continue practising "
                "technical and interview skills."
            )

        if result["internship"] == "No":

            st.markdown(
                "**Additional recommendation: Practical Experience**"
            )

            st.write(
                "Explore internships, live projects and "
                "hands-on development opportunities."
            )

        st.divider()

        st.caption(
            "PlaceMate AI | Skill Gap and Career Readiness Analysis"
        )


# -------------------------------
# 10. IMPROVEMENT ROADMAP
# -------------------------------

elif page == "Improvement Roadmap":

    st.markdown("""
    <style>

    .roadmap-title {
        font-size: 34px;
        font-weight: 750;
        color: #172554;
    }

    .roadmap-subtitle {
        color: #64748b;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .roadmap-card {
        background: linear-gradient(135deg, #ffffff, #eff6ff);
        border: 1px solid #dbeafe;
        border-radius: 15px;
        padding: 20px;
        min-height: 120px;
        box-shadow: 0 4px 14px rgba(30, 64, 175, 0.06);
    }

    .roadmap-label {
        color: #64748b;
        font-size: 14px;
        font-weight: 600;
    }

    .roadmap-value {
        color: #1e40af;
        font-size: 27px;
        font-weight: 750;
        margin-top: 12px;
    }

    .roadmap-box {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 13px;
        padding: 16px;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="roadmap-title">🚀 Your Improvement Roadmap</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="roadmap-subtitle">'
        'Your personalised action plan for stronger placement preparation.'
        '</div>',
        unsafe_allow_html=True
    )

    result = st.session_state.student_result

    if result is None:

        st.info(
            "Complete your placement prediction first "
            "to generate your personalised roadmap."
        )

        if st.button("Go to Placement Prediction"):
            go_to_prediction()

    else:

        # PREPARATION OVERVIEW

        st.subheader("📊 Your Preparation Overview")

        scores = {
            "Academic Performance": result["cgpa"] * 10,
            "Aptitude": result["aptitude"],
            "Communication": result["communication"],
            "Attendance": result["attendance"]
        }

        targets = {
            "Academic Performance": 75,
            "Aptitude": 70,
            "Communication": 70,
            "Attendance": 75
        }

        average_score = sum(scores.values()) / len(scores)

        pending_areas = [
            skill for skill in scores
            if scores[skill] < targets[skill]
        ]

        col1, col2, col3 = st.columns(3)

        cards = [
            (col1, "🎯", "Average Score",
             f"{average_score:.1f}%"),
            (col2, "📌", "Focus Areas",
             str(len(pending_areas))),
            (col3, "💼", "Internship",
             result["internship"])
        ]

        for col, icon, label, value in cards:

            with col:

                st.markdown(f"""
                <div class="roadmap-card">
                    <div>{icon} <span class="roadmap-label">{label}</span></div>
                    <div class="roadmap-value">{value}</div>
                </div>
                """, unsafe_allow_html=True)

        st.divider()

        # PERSONALIZED TASKS

        st.subheader("🎯 Your Priority Action Plan")

        st.write(
            "Complete these tasks to work on your "
            "identified improvement areas."
        )

        tasks = []

        if result["cgpa"] < 7.5:

            tasks.extend([
                (
                    "Academic Improvement",
                    "Revise core subjects for 45 minutes daily.",
                    "High"
                ),
                (
                    "Academic Improvement",
                    "Practise previous semester examination questions.",
                    "Medium"
                )
            ])

        if result["aptitude"] < 70:

            tasks.extend([
                (
                    "Aptitude Preparation",
                    "Practise 15 quantitative aptitude questions daily.",
                    "High"
                ),
                (
                    "Aptitude Preparation",
                    "Solve logical reasoning and problem-solving exercises.",
                    "Medium"
                )
            ])

        if result["communication"] < 70:

            tasks.extend([
                (
                    "Communication Skills",
                    "Practise spoken English for 15 minutes daily.",
                    "High"
                ),
                (
                    "Communication Skills",
                    "Prepare answers for common HR interview questions.",
                    "Medium"
                )
            ])

        if result["attendance"] < 75:

            tasks.append((
                "Attendance Improvement",
                "Maintain regular class attendance and track progress.",
                "High"
            ))

        if result["internship"] == "No":

            tasks.extend([
                (
                    "Practical Experience",
                    "Build a small practical project related to your field.",
                    "High"
                ),
                (
                    "Practical Experience",
                    "Explore suitable internship opportunities.",
                    "Medium"
                )
            ])

        # GENERAL TECHNICAL PREPARATION

        tasks.extend([
            (
                "Technical Preparation",
                "Practise programming questions in Python, Java or C++.",
                "High"
            ),
            (
                "Technical Preparation",
                "Revise data structures and algorithms.",
                "Medium"
            ),
            (
                "Interview Preparation",
                "Attend a mock technical or HR interview.",
                "Medium"
            )
        ])

        st.markdown("### Your Tasks")

        if "roadmap_checks" not in st.session_state:
            st.session_state.roadmap_checks = {}

        completed = 0

        for index, (category, task, priority) in enumerate(tasks):

            col1, col2 = st.columns([5, 1])

            with col1:

                checked = st.checkbox(
                    f"**{task}**",
                    key=f"roadmap_task_{index}"
                )

            with col2:

                if priority == "High":
                    st.error("High")
                else:
                    st.info("Medium")

            if checked:
                completed += 1

            st.caption(category)

        # PROGRESS TRACKER

        st.divider()

        st.subheader("📈 Your Roadmap Progress")

        progress = completed / len(tasks) if tasks else 0

        st.progress(progress)

        col1, col2 = st.columns(2)

        col1.metric(
            "Completed Tasks",
            f"{completed}/{len(tasks)}"
        )

        col2.metric(
            "Completion",
            f"{progress * 100:.1f}%"
        )

        if completed == len(tasks):

            st.success(
                "Excellent! You have completed all roadmap tasks."
            )

        elif completed > 0:

            st.info(
                "Good progress! Keep completing your remaining tasks."
            )

        else:

            st.caption(
                "Start checking off tasks as you complete them."
            )

        st.divider()

        # WEEKLY PREPARATION PLAN

        st.subheader("📅 Your 7-Day Preparation Plan")

        weekly_plan = [
            ("Monday", "Programming practice and core concepts"),
            ("Tuesday", "Quantitative aptitude and reasoning"),
            ("Wednesday", "Data structures and algorithms"),
            ("Thursday", "Communication and spoken English"),
            ("Friday", "Technical interview preparation"),
            ("Saturday", "Project development and practical learning"),
            ("Sunday", "Mock interview and weekly revision")
        ]

        for day, activity in weekly_plan:

            with st.expander(f"📌 {day}"):

                st.write(activity)

        st.divider()

        # FINAL MOTIVATION

        st.markdown("""
        <div class="roadmap-box">
            <h3 style="color:#1e40af;">
                🌟 Your Career Growth Starts Here
            </h3>
            <p style="color:#475569;">
                Consistent practice, technical knowledge and
                communication skills can help you prepare
                more confidently for placement opportunities.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.caption(
            "PlaceMate AI | Personalized Career Improvement Planner"
        )


# -------------------------------
# 11. TEST & ASSESSMENT PAGE
# -------------------------------

elif page == "Test & Assessment":

    show_tests()


# -------------------------------
# 12. FOOTER
# -------------------------------

st.divider()

st.caption(
    "PlaceMate AI | Student Placement Prediction System"
)
