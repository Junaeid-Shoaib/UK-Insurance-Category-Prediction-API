# ---------- Base ----------
FROM python:3.11-slim

# Make Python output unbuffered, keep image smaller
ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# Workdir inside the container
WORKDIR /app

# ---------- Dependencies ----------
# Copy only requirements first (leverages Docker layer cache)
COPY requirements.txt /app/requirements.txt

# Install system deps only if you actually need to compile wheels.
# Most packages (incl. scikit-learn==1.6.1) ship wheels for 3.11, so keep it lean.
RUN python -m pip install --upgrade pip setuptools wheel \
 && python -m pip install -r requirements.txt

# ---------- App code & model ----------
# Copy your FastAPI app, Streamlit app, and model artifact
# (Make sure the model path in app.py points to ./model/uk_insurance_model.pkl)
COPY . .

# (Optional) if you serve any frontend assets, copy them too:
# COPY static/ /app/static/

# Expose FastAPI port (8000) and Streamlit port (8501)
EXPOSE 8000


# ---------- Default command (FastAPI) ----------
# By default, run the API. You can override the CMD at 'docker run' time to launch Streamlit instead.
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
