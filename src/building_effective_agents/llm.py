from dotenv import load_dotenv
from anthropic import Anthropic
import os
import uuid

load_dotenv()

if __name__ == '__main__':
    llm = Anthropic(
        api_key=os.getenv("OPENCODE_GO_API_KEY"),
        base_url=os.getenv("OPENCODE_GO_BASE_URL"),
        default_headers={"x-opencode-session": uuid.uuid4().hex}
    )

    msg = llm.messages.create(
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": "Hi!"
            }
        ],
        model=os.getenv("OPENCODE_GO_MODEL_NAME")
    )

    from rich import print as rp

    rp(msg)

