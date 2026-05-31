import requests

url = "http://localhost:11434/api/generate"

prompts = [
    "Explain Docker",
    "Act as a Senior DevOps Engineer. Explain Docker",
    "Act as a Senior DevOps Engineer. Explain Docker networking with examples",
    "Act as a Senior DevOps Engineer. Explain Docker networking in table format"
]

for i, prompt in enumerate(prompts, start=1):

    response = requests.post(
        url,
        json={
            "model": "llama3.2:latest",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()

    print("\n" + "=" * 60)
    print(f"PROMPT {i}")
    print("=" * 60)

    print("\nPrompt:")
    print(prompt)

    print("\nOutput:")
    print(result["response"])



