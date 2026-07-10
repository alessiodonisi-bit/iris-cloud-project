# Immagine base: variante "slim" per ridurre dimensione e superficie d'attacco
FROM python:3.11-slim

WORKDIR /app

# Copio prima solo requirements.txt per sfruttare la cache dei layer Docker:
# se il codice cambia ma le dipendenze no, questo layer non viene rifatto.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Ora copio il resto del codice
COPY train.py app.py ./

# Alleno il modello in fase di build, cosi' model.joblib e' gia' pronto
# nell'immagine finale
RUN python train.py

EXPOSE 8000

# Healthcheck: verifica periodicamente che l'API risponda su GET /
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/')" || exit 1

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
