import openai

# 🔑 Replace with your OpenAI API key
openai.api_key = "your_api_key_here"

def generate_notes(text):
    prompt = f"""
    You are a helpful AI assistant. Summarize the following text into:
    1. Concise study notes
    2. Key points
    3. Possible exam questions

    Text:
    {text}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",  # Or gpt-4 / gpt-3.5 depending on availability
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )
    
    return response['choices'][0]['message']['content']

# Example usage
if __name__ == "__main__":
    user_text = input("Paste your study material: ")
    notes = generate_notes(user_text)
    print("\n📘 Generated Notes:\n")
    print(notes)
