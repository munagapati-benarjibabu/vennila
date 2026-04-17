from openai import OpenAI

client = OpenAI(
    api_key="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",
    base_url="https://openrouter.ai/api/v1"
)

def get_response(text):
    try:
        response = client.chat.completions.create(
            model="openrouter/auto",   # AUTO FIX
            messages=[
                {"role": "system", "content": "You are Vennila. Reply in same language."},
                {"role": "user", "content": text}
            ],
            extra_headers={
                "HTTP-Referer": "http://localhost",
                "X-Title": "Vennila Assistant"
            }
            
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        print(" AI Error:", e)
        return "Sorry, I am having trouble right now."