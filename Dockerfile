# Use a minimal base image with Python 3.9 installed
FROM python:3.9-slim

# Set the working directory inside the container to /app
WORKDIR /app

# Copy all files from the current directory on the host to the container's /app directory
COPY . .

# Install the Python dependencies listed in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Expose the default port (documentation; Render detects the bound port automatically)
EXPOSE 7860

# Run the Flask app with Gunicorn.
# ${PORT:-7860} = "use the PORT environment variable if the host sets one, else 7860"
CMD gunicorn --bind 0.0.0.0:${PORT:-7860} app:app
