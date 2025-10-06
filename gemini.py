from google import genai
from markdownify import markdownify as md_to_text



API_KEY="AIzaSyApb0p8KnLCc5fdv9wEEoemnkT1Dz29kuk"
client=genai.Client(api_key=API_KEY)

while True:
    text=input("ASK QUESTION: ")
    response=client.models.generate_content(
    model="gemini-2.5-flash",
    contents=text
    )
    clean_text =" ".join(response.text.split())
    
    print(clean_text)
