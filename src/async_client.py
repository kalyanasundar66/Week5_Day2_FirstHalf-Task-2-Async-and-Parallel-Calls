
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI


# Load environment variables
load_dotenv()

# Global asynchronous client
_client = None


def get_client():
    """
    Create or return the asynchronous OpenAI client.
    """

    global _client

    if _client is None:

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is missing. Check your .env file."
            )

        base_url = os.getenv(
            "OPENAI_BASE_URL",
            "https://api.groq.com/openai/v1"
        )

        _client = AsyncOpenAI(
    api_key=api_key,
    base_url=base_url,
    timeout=float(
        os.getenv("REQUEST_TIMEOUT", "60")
    ),
    max_retries=0
)

    return _client


async def ask(q):
    """
    Send an asynchronous question to the LLM.

    Args:
        q: User question.

    Returns:
        LLM response as text.
    """

    if not q or not q.strip():
        raise ValueError("Question cannot be empty.")

    client = get_client()

    model = os.getenv(
        "LLM_MODEL",
        "openai/gpt-oss-120b"
    )

    response = await client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": q
            }
        ],
        temperature=0.3,
        max_tokens=300
    )

    if not response.choices:
        raise RuntimeError("LLM returned no choices.")

    content = response.choices[0].message.content

    if not content:
        raise RuntimeError("LLM returned empty content.")

    return content.strip()


async def close_client():
    """
    Close the asynchronous API connection.
    """

    global _client

    if _client is not None:
        await _client.close()
        _client = None
