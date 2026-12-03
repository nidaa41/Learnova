import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

print("Models your Groq key can use:\n")
names = sorted(m.id for m in client.models.list().data)
for name in names:
    print("  ", name)

print("\nTesting chat models...\n")
for name in names:
    if any(skip in name for skip in ("whisper", "tts", "guard", "playai", "orpheus")):
        continue  # skip audio / safety models
    try:
        r = client.chat.completions.create(
            model=name, messages=[{"role": "user", "content": "Reply with just: OK"}], max_tokens=5)
        print(f"  WORKS    {name}  ->  {r.choices[0].message.content.strip()}")
    except Exception as e:
        print(f"  FAILED   {name}  ->  {str(e)[:60]}")