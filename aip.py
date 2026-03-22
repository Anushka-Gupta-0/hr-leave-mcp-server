from google import genai

# Put your API key directly here
client = genai.Client(api_key="GOOGLE_API_KEY")

response = client.models.generate_content(
    model="gemini-1.5-flash",
    contents="Who is the best French painter?"
)

print(response.text)