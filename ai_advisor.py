import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)


def generate_security_report(result):

    print("Inside generate_security_report()")

    prompt = f"""
You are an AI cybersecurity advisor for a password security application
called Kavach Pro.

Analyze the following password security result:

Security Score: {result.get("score")}
Strength: {result.get("strength")}
Entropy: {result.get("entropy")} bits
Estimated Crack Time: {result.get("crack_time")}
Breach Status: {result.get("breach")}
Recommendations: {result.get("suggestions")}

Write a short and useful security report.

Include:
1. Overall security assessment
2. Why the password received this score
3. Main security risks
4. Practical recommendations

Keep the response between 80 and 120 words.

Do NOT reveal, repeat, or guess the actual password.
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=prompt
        )

        print("Gemini response received")

        if response.text:
            return response.text.strip()

        return "Gemini returned an empty security report."

    except Exception as e:

        print("Gemini Error:", e)

        return "AI Security Advisor is currently unavailable."