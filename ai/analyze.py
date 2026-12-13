
import os
import sys
from openai import OpenAI

endpoint = os.environ["FOUNDRY_ENDPOINT"].rstrip("/")
api_key = os.environ["FOUNDRY_API_KEY"]
model = os.environ["FOUNDRY_MODEL"].strip()

print("Foundry endpoint:", endpoint)
print("Deployment name:", repr(model))

if not model:
    raise SystemExit("ERROR: FOUNDRY_MODEL is empty")

if not os.path.exists(sys.argv[1]):
    raise SystemExit("ERROR: Build log not found")

client = OpenAI(
    base_url=f"{endpoint}/openai/v1/",
    api_key=api_key
)

with open(sys.argv[1], "r", encoding="utf-8",
          errors="replace") as f:
    logs = f.read()

try:
    print("Sending request to Azure Foundry...")

    response = client.chat.completions.create(
        model=model,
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
                4. Troubleshooting commands
                5. Prevention steps

                Use only evidence from the supplied logs.
                """
            },
            {
                "role": "user",
                "content": logs[-15000:]
            }
        ]
    )

    report = response.choices[0].message.content

    with open("ai-report.md", "w", encoding="utf-8") as f:
        f.write("# AI Build Failure Analysis\n\n")
        f.write(report)

    print("AI analysis completed successfully!")
    print(report)

except Exception as e:
    print("AI API request failed:", str(e))
    raise
