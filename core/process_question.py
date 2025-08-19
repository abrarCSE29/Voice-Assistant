import os
import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama.llms import OllamaLLM
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def process_user_answer(data: dict):
    print(data)
    """
    Processes a user's answer to a questionnaire question using a Google LLM.

    Args:
        data (dict): A dictionary containing 'questionnaire' and 'answer'.
                     'questionnaire' is another dict with 'question' and 'options'.

    Returns:
        str: The option selected by the LLM based on the user's answer.
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable not set. Please create a .env file and add it there.")

    # llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key)
    llm = OllamaLLM(model="gemma3:1b")

    question = data.get("questionnaire", {}).get("question")
    options = data.get("questionnaire", {}).get("options", [])
    answer = data.get("answer")

    if not all([question, options, answer]):
        return "Error: Invalid input data."

    options_str = "\n".join([f"- {opt}" for opt in options])

    template = """
    You are a helpful assistant. Your task is to analyze a user's answer to a question and match it to one of the given options.
    
    Question: {question}
    
    Options:
    {options}
    
    User's Answer: {answer}
    
    Based on the user's answer, which of the options is the correct choice? Please output only the name of the option and nothing else.
    """

    prompt = PromptTemplate.from_template(template)
    
    chain = prompt | llm | StrOutputParser()

    result = chain.invoke({
        "question": question,
        "options": options_str,
        "answer": answer
    })

    return result.strip()

# Example Usage:
if __name__ == "__main__":
    try:
        with open("questions.json", "r") as f:
            questions_data = json.load(f)
        
        for i, item in enumerate(questions_data):
            print(f"--- Processing Question #{i+1} ---")
            print(f"Question: {item['questionnaire']['question']}")
            print(f"Options : {item['questionnaire']['options']}")
            print(f"User's Answer: {item['answer']}")

            selected_option = process_user_answer(item)
            print(f"LLM Selected Option: {selected_option}")
            print("-" * 20)

    except FileNotFoundError:
        print("Error: questions.json not found. Please create it in the 'core' directory.")
    except ValueError as e:
        print(e)
