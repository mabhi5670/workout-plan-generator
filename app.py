
import streamlit as st

from workout_service import generate_workout_plan


# Page configuration
st.set_page_config(
    page_title="Workout Plan Generator",
    page_icon="💪",
    layout="centered"
)


# Application heading
st.title("💪 Workout Plan Generator")

st.write("Generate a personalized workout plan using AI.")

st.subheader("Tell us about your fitness goals")


# Collect user inputs

goal = st.selectbox(
    "What is your fitness goal?",
    [
        "Build muscle",
        "Lose fat",
        "General fitness",
        "Improve endurance"
    ]
)


experience = st.selectbox(
    "What is your experience level?",
    ["Beginner", "Intermediate", "Advanced"]
)


days = st.slider(
    "How many days can you work out per week?",
    min_value=1,
    max_value=7,
    value=3
)


equipment = st.selectbox(
    "What equipment do you have?",
    ["No equipment", "Home dumbbells", "Full gym"]
)


limitations = st.text_area(
    "Any injuries or physical limitations? (Optional)",
    placeholder="Example: Knee discomfort, shoulder pain..."
)


# Generate workout plan

if st.button("Generate Workout Plan", type="primary"):

    # Remove previous plan before generating a new one
    st.session_state.pop("workout_plan", None)

    try:

        with st.spinner("Creating your personalized workout plan..."):

            plan = generate_workout_plan(
                goal=goal,
                experience=experience,
                workout_days=days,
                equipment=equipment,
                limitations=limitations
            )

            st.session_state["workout_plan"] = plan

    except ValueError as error:
        st.error(str(error))

    except RuntimeError as error:
        st.error(str(error))


# Display generated plan

if "workout_plan" in st.session_state:

    st.subheader("Your Personalized Workout Plan")

    plan = st.session_state["workout_plan"]

    st.markdown(plan)

    # Download option
    st.download_button(
        label="📥 Download Workout Plan",
        data=plan,
        file_name="my_workout_plan.txt",
        mime="text/plain"
    )
