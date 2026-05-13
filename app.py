from flask import Flask, render_template, request
import boto3
import os

app = Flask(__name__)

# AWS credentials
AWS_ACCESS_KEY = "YOUR_ACCESS_KEY"
AWS_SECRET_KEY = "YOUR_SECRET_KEY"

BUCKET_NAME = "swarnima-cloud-storage-2026"

# S3 client
s3 = boto3.client(
    "s3",
    aws_access_key_id="AWS_ACCESS_KEY",
    aws_secret_access_key="AWS_SECRET_KEY",
    region_name="ap-south-1"
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files["file"]

    if file:
        s3.upload_fileobj(file, BUCKET_NAME, file.filename)
        return f"{file.filename} uploaded successfully!"

    return "No file selected"

if __name__ == "__main__":
    app.run(debug=True)