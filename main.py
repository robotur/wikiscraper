from google import genai
import os
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

prompt = input("Ask something")

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents=prompt
)

print(response.text)