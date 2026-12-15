FROM aquasec/trivy:0.58.0 AS trivy

FROM python:3.12-slim
COPY --from=trivy /usr/local/bin/trivy /usr/local/bin/trivy
WORKDIR /srv
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn
COPY app ./app
RUN useradd -r -u 10001 appuser && mkdir /home/appuser && chown appuser /home/appuser
USER appuser
ENV HOME=/home/appuser
EXPOSE 5000
HEALTHCHECK CMD python -c "import urllib.request;urllib.request.urlopen('http://localhost:5000/health')"
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app.main:app"]