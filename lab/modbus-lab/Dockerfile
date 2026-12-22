# Pinned so the datastore/client API never drifts under the reader (see chapter note).
FROM python:3.12-slim
WORKDIR /lab
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY plc_sim.py .
EXPOSE 5020
CMD ["python", "plc_sim.py"]
