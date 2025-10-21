# Use official lightweight Python image
FROM python:3.10-slim

# Set working directory inside container
WORKDIR /app

# Copy current folder contents into container
COPY . /app

# Upgrade pip and install dependencies
RUN pip install --upgrade pip setuptools wheel
RUN pip install -r requirements.txt

# Expose the port Gradio will use
EXPOSE 7860

# Command to run your chatbot
CMD ["python", "chatbot.py"]
