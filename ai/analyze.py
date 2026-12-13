
import os
import sys
from openai import AzureOpenAI

# Validate input
if len(sys.argv) < 2:
    raise SystemExit("Usage: python ai/analyze.py build.log")

log_file = sys.argv[1]

if not os.path.exists(log_file):
    raise SystemExit("Build log not found")

with open(log_file, "r", encoding="utf-8", errors="replace") as f:
    logs = f.read()

client = AzureOpenAI(
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    api_version=os.environ["AZURE_OPENAI_API_VERSION"]
)

response = client.chat.completions.create(
    model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
    messages=[
        {
            "role": "system",
            "content": """
            You are a Senior DevOps Engineer.

            Analyze the Maven build failure.

            Provide:
            1. Error details
            2. Possible root cause
            3. Recommended solution
            4. Commands to troubleshoot
            5. Prevention steps

            Only use evidence from the supplied logs.
            Do not invent root causes.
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

with open("ai-report.md", "w", encoding="utf-8") as f:
    f.write("# AI Build Failure Analysis\n\n")
    f.write(report)

print(report)
