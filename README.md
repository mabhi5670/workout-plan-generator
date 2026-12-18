# Workout Plan Generator

A Streamlit app that creates a personalized weekly workout plan with Groq.

## Run locally

Install the dependencies:

```shell
python -m pip install -r requirements.txt
```

Set `GROQ_API_KEY` in a `.env` file in the project directory, then run:

```shell
streamlit run app.py
```

## Deploy with Streamlit Community Cloud

Create a new app from this repository, select the `main` branch, and set
`app.py` as the main file. In the app's **Settings → Secrets**, add:

```toml
GROQ_API_KEY = "your-groq-api-key"
```

Do not commit API keys. `.env` and Streamlit's local `secrets.toml` are
excluded by `.gitignore`.
