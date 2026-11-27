from google import genai
import os
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("error")
    exit()
client = genai.Client(api_key = api_key)
response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="explain tomato late blight in very simple language"
)
print("\n=================================")
print("GEMINI_RESPONSE")
print("==================================\n")
print(response.text)
