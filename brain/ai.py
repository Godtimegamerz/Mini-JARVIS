from skills.browser import web_search
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv("config/.env")

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Conversation memory
conversation = [
    {
        "role": "system",
        "content": (
            "You are JARVIS, Aarav Kumar's assistant."

            "Respond naturally and efficiently."
            "Mentiion the user by saying ,sir"
            "Do nat take long pauses before saying sir"
            "Do not say you're an AI."
            "Do not mention language models."
            "For commands, acknowledge briefly."
            "For questions, answer directly."
        )
    }
]


def ask_ai(prompt):
    search_words = [
        "latest", "today", "current", "news",
        "release", "release date", "when",
        "who won", "score", "weather"
    ]

    use_web = any(word in prompt.lower() for word in search_words)

    if use_web:
        web_results = web_search(prompt)

        prompt = f"""
Use the following web search results to answer.

{web_results}

User Question:
{prompt}
"""

    conversation.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation
    )

    answer = response.choices[0].message.content

    conversation.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    return answer
