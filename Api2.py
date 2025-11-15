from google import genai

client = genai.Client(
    api_key ="AIzaSyBm47LrJ_kQL9a7ED99fwMVax0nqFznqj8"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents = "Explain how ai works in few words"

)

print(response.text)