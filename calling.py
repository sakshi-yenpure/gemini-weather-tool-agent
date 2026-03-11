from google import genai

# 1. Define a tool
def get_current_weather(location: str):
    """Returns the weather for a given location."""
    if "mumbai" in location.lower():
        return "Hot and humid, 32°C"
    return "22°C and sunny"

# 2. Initialize client
client = genai.Client(api_key="YOUR_API_KEY")

# 3. Ask the model
response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="What is the weather like in Mumbai today?"
)

print(response.text)