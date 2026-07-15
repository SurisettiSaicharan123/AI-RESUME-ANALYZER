import streamlit as st

from parser import extract_text
from skills import find_skills
from ats import calculate_score
from ai_suggestions import get_suggestions
from report import generate_report
from ranking import rank_resumes
from matcher import calculate_match
from login import login_page

from database import (
    create_database,
    save_history,
    get_history,
    get_total_resumes,
    get_average_score,
    get_highest_score
)

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# -------------------------------------------------
# DATABASE
# -------------------------------------------------

create_database()

# -------------------------------------------------
# SESSION STATE
# -------------------------------------------------

if "attempts" not in st.session_state:
    st.session_state.attempts = 0

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "user_id" not in st.session_state:
    st.session_state.user_id = None

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------

page = st.sidebar.selectbox(
    "Navigation",
    [
        "Resume Analyzer",
        "History",
        "Resume Ranking"
        "profile"
    ]
)

# Logged-in user
if st.session_state.logged_in:

    st.sidebar.success(
        f"👋 Welcome {st.session_state.username}"
    )

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.user_id = None

        st.rerun()

# -------------------------------------------------
# DASHBOARD
# -------------------------------------------------

st.title("📄 AI Resume Analyzer")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Resumes",
    get_total_resumes()
)

col2.metric(
    "Average ATS",
    f"{get_average_score()}%"
)

col3.metric(
    "Highest ATS",
    f"{get_highest_score()}%"
)

st.divider()

# ==================================================
# RESUME ANALYZER
# ==================================================

if page == "Resume Analyzer":

    # -----------------------------
    # Free Trial
    # -----------------------------

    if (
        st.session_state.attempts >= 2
        and not st.session_state.logged_in
    ):

        st.warning("🔒 Your 2 Free Analyses Are Over")
        st.info("Please Login or Create an Account to Continue")

        login_page()

        st.stop()

    # -----------------------------
    # Resume Upload
    # -----------------------------

    job_description = st.text_area(
        "Paste Job Description",
        key="job_description"
    )

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx"]
    )

    if uploaded_file is not None:

        st.write("**File Name:**", uploaded_file.name)
        st.write("**File Size:**", uploaded_file.size, "bytes")

        # -----------------------------
        # Extract Resume
        # -----------------------------

        text = extract_text(uploaded_file)

        st.subheader("📄 Extracted Resume")

        st.write(text)

        # -----------------------------
        # Skills
        # -----------------------------

        skills = find_skills(text)

        st.subheader("🛠 Skills Detected")

        if skills:
            st.success(", ".join(skills))
        else:
            st.warning("No skills detected.")

        # -----------------------------
        # ATS Score
        # -----------------------------

        score = calculate_score(skills)

        st.subheader("⭐ ATS Score")

        st.metric(
            "Score",
            f"{score}%"
        )

        st.progress(score)

        # -----------------------------
        # Defaults
        # -----------------------------

        missing_skills = []
        matched_skills = []
        match_percentage = 0

        suggestions = "No Job Description Provided"

        # -----------------------------
        # Resume Matching
        # -----------------------------

        if job_description.strip():

            job_skills = find_skills(job_description)

            (
                match_percentage,
                matched_skills,
                missing_skills
            ) = calculate_match(
                skills,
                job_skills
            )

            st.subheader("🎯 Resume Match")

            st.metric(
                "Match",
                f"{match_percentage}%"
            )

            st.progress(match_percentage)

            # Matching Skills

            st.subheader("✅ Matching Skills")

            if matched_skills:

                st.success(
                    ", ".join(matched_skills)
                )

            else:

                st.warning(
                    "No matching skills found."
                )

            # Missing Skills

            st.subheader("❌ Missing Skills")

            if missing_skills:

                st.error(
                    ", ".join(missing_skills)
                )

            else:

                st.success(
                    "No Missing Skills"
                )

            # AI Suggestions

            suggestions = get_suggestions(
                text,
                missing_skills
            )

            st.subheader("🤖 AI Suggestions")

            st.write(suggestions)

        # -----------------------------
        # Save History
        # -----------------------------

        save_history(
            uploaded_file.name,
            score,
            skills,
            missing_skills
        )

        st.session_state.attempts += 1

        st.success("Resume Analysis Saved Successfully!")

        # -----------------------------
        # Generate PDF Report
        # -----------------------------

        report_path = generate_report(
            score,
            skills,
            missing_skills,
            suggestions
        )

        with open(report_path, "rb") as pdf:

            st.download_button(
                "📄 Download ATS Report",
                pdf,
                file_name="ATS_Report.pdf",
                mime="application/pdf"
            )


# ==================================================
# HISTORY
# ==================================================

elif page == "History":

    st.header("📜 Resume History")

    history = get_history()

    if history:

        st.success(f"Total Records: {len(history)}")

        for index, item in enumerate(history, start=1):

            with st.expander(f"📄 {index}. {item[0]}"):

                st.write("⭐ ATS Score:", f"{item[1]}%")

                st.write("🛠 Skills:")

                st.info(item[2])

                st.write("❌ Missing Skills:")

                if item[3]:
                    st.error(item[3])
                else:
                    st.success("No Missing Skills")

                st.write("📅 Uploaded On:")

                st.write(item[4])

    else:

        st.info("No Resume History Found.")

# ==================================================
# RESUME RANKING
# ==================================================

elif page == "Resume Ranking":

    st.header("🏆 Resume Ranking")

    st.write(
        "Upload multiple resumes to compare ATS scores."
    )

    uploaded_files = st.file_uploader(
        "Upload Multiple Resumes",
        type=["pdf", "docx"],
        accept_multiple_files=True,
        key="ranking_upload"
    )

    if uploaded_files:

        rankings = rank_resumes(uploaded_files)

        if rankings:

            st.success(
                f"{len(rankings)} resumes analyzed successfully."
            )

            st.subheader("🏅 Final Rankings")

            for i, resume in enumerate(rankings, start=1):

                if i == 1:
                    medal = "🥇"

                elif i == 2:
                    medal = "🥈"

                elif i == 3:
                    medal = "🥉"

                else:
                    medal = "🏅"

                with st.expander(
                    f"{medal} Rank {i} - {resume['filename']}"
                ):

                    st.metric(
                        "ATS Score",
                        f"{resume['score']}%"
                    )

                    st.write("### Skills")

                    if resume["skills"]:

                        st.success(
                            ", ".join(resume["skills"])
                        )

                    else:

                        st.warning(
                            "No skills detected."
                        )

                    if "error" in resume:

                        st.error(
                            resume["error"]
                        )

            # -----------------------------
            # Top Resume
            # -----------------------------

            winner = rankings[0]

            st.divider()

            st.subheader("🏆 Best Resume")

            st.success(
                f"🥇 {winner['filename']}"
            )

            st.metric(
                "Highest ATS Score",
                f"{winner['score']}%"
            )

        else:

            st.warning("No resumes uploaded.")




# ==================================================
# PROFILE
# ==================================================

elif page == "Profile":

    st.header("👤 User Profile")

    if st.session_state.logged_in:

        st.success("You are logged in.")

        st.write("### Username")
        st.info(st.session_state.username)

        st.write("### User ID")
        st.info(st.session_state.user_id)

        st.write("### Free Analyses Used")
        st.metric(
            "Attempts",
            st.session_state.attempts
        )

        st.divider()

        st.subheader("Account Actions")

        if st.button("🔄 Reset Trial Counter"):

            st.session_state.attempts = 0

            st.success("Trial counter reset!")

        if st.button("🚪 Logout"):

            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.user_id = None

            st.success("Logged out successfully.")

            st.rerun()

    else:

        st.warning("You are not logged in.")

        login_page()

    st.divider()

    st.subheader("📄 Project Information")

    st.write("""
    **AI Resume Analyzer**

    Features:

    ✅ Resume Parsing

    ✅ ATS Score

    ✅ Resume Match Percentage

    ✅ Skill Detection

    ✅ AI Suggestions

    ✅ Resume Ranking

    ✅ Resume History

    ✅ PDF Report

    ✅ Login & Signup

    ✅ SQLite Database
    """)

