
import os
import sys
from openai import OpenAI

endpoint = os.environ["FOUNDRY_ENDPOINT"].rstrip("/")

client = OpenAI(
    base_url=f"{endpoint}/openai/v1/",
    api_key=os.environ["FOUNDRY_API_KEY"]
)

with open(sys.argv[1], "r", errors="replace") as f:
    logs = f.read()

response = client.chat.completions.create(
    model=os.environ["FOUNDRY_MODEL"],
    messages=[
        {
            "role": "system",
            "content": """
            You are an experienced DevOps engineer.
            Analyze Maven build failures.

            Provide:
            1. Error details
            2. Possible root cause
            3. Recommended solution
            4. Troubleshooting commands
            5. Prevention steps

            Use only evidence from the supplied logs.
            """
        },
        {
            "role": "user",
            "content": logs[-15000:]
        }
    ],
    temperature=0.2
)

report = response.choices[0].message.content

with open("ai-report.md", "w") as f:
    f.write(report)

print(report)
