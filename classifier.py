import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

print(os.getenv("OPENAI_API_KEY"))

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

CLASSIFIER_PROMPT = """
You are an intent classifier.

Classify the user message into one of these labels:
code, data, writing, career, unclear

Return ONLY a valid JSON object in this format:

{
"intent": "label",
"confidence": 0.0
}

Do not include explanations.
Do not include text before or after JSON.
"""



def classify_intent(message):

    message = message.lower()

    if any(word in message for word in ["python","code","bug","function","program","loop"]):
        return {"intent":"code","confidence":0.9}

    elif any(word in message for word in ["data","average","mean","statistics","dataset"]):
        return {"intent":"data","confidence":0.9}

    elif any(word in message for word in ["write","paragraph","sentence","grammar","tone"]):
        return {"intent":"writing","confidence":0.9}

    elif any(word in message for word in ["career","job","interview","resume"]):
        return {"intent":"career","confidence":0.9}

    else:
        return {"intent":"unclear","confidence":0.3}