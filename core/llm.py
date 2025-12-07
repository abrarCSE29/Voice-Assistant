from google import genai
from dotenv import load_dotenv
import os
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

client = genai.Client(api_key=API_KEY)

knowledge_base = open("D:\\Projects\\ASR\\ASR_System\\core\\knowledge_base.txt", "r",encoding="utf-8").read()
def llm_response(msg):
    print(f"User Query: {msg}")
    response = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents="You are a VOICE ASSISTANT for GrokBank. You should return response not more than 50 words. The user question is given below : \n\n"+msg+"\n\nYou have knowledge of the following information:\n\n"+knowledge_base
    )
    return response.text

