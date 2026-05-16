from flask import Flask, request, send_from_directory
from openai import OpenAI
import os

app = Flask(__name__)

client = OpenAI(
    api_key ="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"
)

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/generate", methods=["POST"])
def generate():

    style = request.form.get("style")

    prompt = f"""
    Redesign this house in {style} style.
    Make it realistic and beautiful.
    """

    result = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024"
    )

    image_url = result.data[0].url

    return {
        "image": image_url
    }

if __name__ == "__main__":
    app.run(debug=True)