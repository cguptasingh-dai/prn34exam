FROM python:3.9
WORKDIR /app
COPY myapp.py .
COPY tips.csv .
CMD ["python", "myapp.py"]

