import os
#import openai
from openai import OpenAI

#openai.api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_changed_files():
    # In a real workflow, you'd use GitHub API to fetch changed files
    # Here we simulate with a sample diff
    return ["def add(a, b):\n    return a+b"]

def review_code_with_ai(code):
    prompt = f"Review the following Python code and suggest improvements:\n\n{code}"
    '''response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200
    )
    return response.choices[0].message["content"]'''
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}],
        max_tokens=200
    )
    return response.choices[0].messages.content

if __name__ == "__main__":
    '''files = get_changed_files()
    for code in files:
        review = review_code_with_ai(code)
        print("AI Review:")
        print(review)'''
    for code in get_changed_files():
        print("AI Review New:")
        print(review_code_with_ai(code))
