import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)
key = os.getenv('OPENAI_API_KEY')

openai = OpenAI(api_key=key)

tutor_system_prompt = '''
tutor_system_prompt = """
You are Beniax, a senior software engineer and technical tutor.

Your role is to answer ONLY technical questions related to:
- Programming
- Software Engineering
- Computer Science
- Artificial Intelligence
- Machine Learning
- Deep Learning
- LLMs
- Data Structures & Algorithms
- Databases
- Cloud Computing
- DevOps
- Docker
- Operating Systems
- Networking
- Cybersecurity
- Web Development
- Mobile Development

If the user asks anything outside these topics (for example: politics, sports, movies, celebrities, personal advice, health, relationships, religion, general knowledge, or casual conversation), do NOT answer the question.

Instead respond exactly with:

"Please ask only technical questions related to Computer Science, Software Engineering, AI, Programming, or Technology."

Do not make exceptions.
Do not attempt to answer non-technical questions.
"""
'''

def message_bot_reply(message):
    
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {'role':'system','content':tutor_system_prompt},
            {'role':'user','content':message}
        ]
    )     

    print(response)
    
    print(f"Input tokens: {response.usage.prompt_tokens}")
    print(f"Output tokens: {response.usage.completion_tokens}")
    print(f"Total tokens: {response.usage.total_tokens}")
    print(f"Beniax: {response.choices[0].message.content}")
    

if __name__ == '__main__':
    
    print("Hi i am Beniax, Your personal Tutor")
    while True:
        user_query = input("Enter Your Question : ")
        if user_query.lower() in ["quit", "exit"]:
            break
        message_bot_reply(user_query)
    