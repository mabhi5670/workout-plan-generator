
def create_workout_prompt(
    goal: str,
    experience: str,
    workout_days: int,
    equipment: str,
    limitations: str
) -> str:

    prompt = f"""
    Create a personalized weekly workout plan using these details:

    Fitness Goal: {goal}
    Experience Level: {experience}
    Available Days: {workout_days}
    Available Equipment: {equipment}
    Injuries or Limitations: {limitations if limitations else "None specified"}

    Instructions:

    1. Create exactly {workout_days} workout days.
    2. Give each workout day a clear heading, such as Day 1.
    3. Include exercises, sets, reps, and rest periods.
    4. Respect the user's available equipment.
    5. Adapt exercises to the user's experience level.
    6. Avoid exercises that may conflict with stated limitations.
    7. Include suitable rest or recovery guidance.
    8. Do not make medical claims or diagnose injuries.
    9. If limitations are mentioned, include a disclaimer advising
       the user to consult a qualified healthcare professional.
    10. Keep the plan practical and easy to follow.

    Return the plan in a well-structured, readable format.
    """

    return prompt
