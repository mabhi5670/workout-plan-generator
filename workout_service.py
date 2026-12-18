
from config import get_groq_client
from prompts import create_workout_prompt


def generate_workout_plan(
    goal: str,
    experience: str,
    workout_days: int,
    equipment: str,
    limitations: str
) -> str:

    # Validate workout days
    if workout_days < 1 or workout_days > 7:
        raise ValueError("Workout days must be between 1 and 7.")

    try:

        # Get Groq client
        client = get_groq_client()

        # Create prompt
        prompt = create_workout_prompt(
            goal=goal,
            experience=experience,
            workout_days=workout_days,
            equipment=equipment,
            limitations=limitations
        )

        # Send request to Groq
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a careful and knowledgeable "
                        "fitness planning assistant."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )

        # Extract response
        plan = response.choices[0].message.content

        # Check empty response
        if not plan or not plan.strip():
            raise ValueError("The AI returned an empty workout plan.")

        return plan

    except ValueError:
        raise

    except Exception as error:
        raise RuntimeError(
            "Unable to generate workout plan. "
            "Please check your API connection and try again."
        ) from error
