import os
from google import genai

# Get a free key at https://aistudio.google.com/apikey and set it first:
#   Windows (cmd):  set GEMINI_API_KEY=your_key
#   Linux / macOS:  export GEMINI_API_KEY=your_key
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise SystemExit("Set the GEMINI_API_KEY environment variable first.")

client = genai.Client(api_key=api_key)
MODEL = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")

print(f"Generative AI chatbot ({MODEL}). Type 'exit' to quit.")
while True:
    prompt = input("\nYou: ").strip()
    if prompt.lower() in ("exit", "quit"):
        print("Goodbye!")
        break
    if not prompt:
        continue
    response = client.models.generate_content(model=MODEL, contents=prompt)
    print("AI:", response.text)
