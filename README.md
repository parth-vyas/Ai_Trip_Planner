# AI Trip Planner

## Run locally

Start the FastAPI backend in one terminal (keep it running):

```powershell
python main.py
```

Start the Streamlit interface in a second terminal:

```powershell
streamlit run streamlit_app.py
```

The interface sends requests to `http://127.0.0.1:8000/query`. The backend must
be running before submitting a question.