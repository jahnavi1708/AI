
import streamlit as st

st.set_page_config(
    page_title="Sleep Score Analyzer",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Sleep Score Analyzer")
st.write("Calculate your Sleep Score based on your lifestyle.")

def calculate_sleep_score(duration, quality, stress, activity, disorder):

    if 7 <= duration <= 9:
        duration_score = 100
    elif duration < 7:
        duration_score = (duration / 7) * 100
    else:
        duration_score = (9 / duration) * 100

    quality_score = quality * 10
    stress_score = (10 - stress) * 10
    activity_score = min(activity / 60 * 100, 100)

    if disorder == "None":
        disorder_score = 100
    else:
        disorder_score = 0

    sleep_score = (
        0.30 * duration_score
        + 0.25 * quality_score
        + 0.20 * stress_score
        + 0.15 * activity_score
        + 0.10 * disorder_score
    )

    return round(sleep_score, 2)


st.header("Calculate Your Sleep Score")

duration = st.number_input(
    "Sleep Duration (hours)",
    min_value=0.0,
    max_value=24.0,
    value=7.0
)

quality = st.slider(
    "Quality of Sleep (1-10)", 1, 10, 7
)

stress = st.slider(
    "Stress Level (1-10)", 1, 10, 5
)

activity = st.number_input(
    "Physical Activity (minutes)",
    min_value=0,
    max_value=300,
    value=60
)

disorder = st.selectbox(
    "Sleep Disorder",
    ["None", "Insomnia", "Sleep Apnea"]
)

if st.button("Calculate Sleep Score"):
    score = calculate_sleep_score(
        duration, quality, stress, activity, disorder
    )

    st.metric("Your Sleep Score", f"{score}/100")
    st.progress(min(score / 100, 1.0))

    if score >= 80:
        st.success("Good sleep score!")
    elif score >= 60:
        st.info("Moderate sleep score.")
    else:
        st.warning("Your score indicates areas for improvement.")

st.caption(
    "This is an educational score based on your project's formula, "
    "not a medical assessment."
)
