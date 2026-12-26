# A COVID-19 DATA DASHBOARD

I made this application specifically desgined to display COVID-19 data in different countries around the world. It is a Streamlit web application. Users who use my web application can log in, register, filter data, use sliders, manage and delete records, and ask an AI Chatbot questions about the COVID-19 dataset

**Data:** COVID-19 API data from [disease.sh](https://disease.sh/).

## Run it

```bash
uv pip install requests pandas bcrypt streamlit openai
python fetch_data.py
python load_data.py
python -m streamlit run main.py
```

To use the AI chatbot "Ask AI", copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your Groq API key in it (do not ever upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | Gets the data from the API |
| `load_data.py` | Copies it into the database |
| `main.py`, `pages/` | The Streamlit app |
| `app_model/` | The code: database, users, data, login state, and AI |