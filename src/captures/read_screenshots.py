import base64
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.environ["GROQ_API_KEY"])

MODEL = "qwen/qwen3.8-27b"  # must be a vision-capable model on Groq
SCREENSHOTS_DIR = Path(__file__).resolve().parents[2] / "data" / "input" / "screenshots"
PROMPT = "Extract all the workout data visible in this screenshot."


def image_to_data_url(path: Path) -> str:
    encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:image/jpeg;base64,{encoded}"


def read_screenshot(path: Path) -> None:
    completion = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": PROMPT},
                    {"type": "image_url", "image_url": {"url": image_to_data_url(path)}},
                ],
            }
        ],
        temperature=0.6,
        max_completion_tokens=2048,
        top_p=0.95,
        stream=True,
    )
    for chunk in completion:
        print(chunk.choices[0].delta.content or "", end="")
    print()


if __name__ == "__main__":
    for path in sorted(SCREENSHOTS_DIR.glob("*.jpg")):
        print(f"\n=== {path.name} ===")
        read_screenshot(path)
