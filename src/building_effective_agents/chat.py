from dotenv import load_dotenv
from anthropic import Anthropic
import os
import uuid

load_dotenv()

class ChatBot:
    def __init__(self):
        self._llm = Anthropic(
        api_key=os.getenv("OPENCODE_GO_API_KEY"),
        base_url=os.getenv("OPENCODE_GO_BASE_URL"),
        default_headers={"x-opencode-session": uuid.uuid4().hex}
        )
        self._msgs = []

    def chat(self, input: str) -> str:
        """最简维护消息对话历史, 最简输入输出"""
        self._msgs.append({
                "role": "user",
                "content": input
        })

        out = self._llm.messages.create(
            max_tokens=1024,
            messages = self._msgs,
            model=os.getenv("OPENCODE_GO_MODEL_NAME"),
        )

        self._msgs.append({
            "role": "assistant",
            "content": out.content[-1].text
        })

        return out.content[-1].text

if __name__ == '__main__':
    bot = ChatBot()

    from rich.prompt import Prompt
    from rich.console import Console
    from rich.markdown import Markdown

    console = Console()

    while True:
        input = Prompt.ask("[green]you")
        with console.status("[cyan]thinking[/]", spinner="dots"):
            output = bot.chat(input)
        console.print(f"[bold cyan]bot: {output}[/]")
    
        

