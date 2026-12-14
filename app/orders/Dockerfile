FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=8080 CATALOG_URL=http://catalog:8080
WORKDIR /app
COPY main.py .
RUN addgroup --system app && adduser --system --ingroup app app
USER app
EXPOSE 8080
CMD ["python", "main.py"]
