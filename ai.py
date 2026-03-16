import os
from dotenv import load_dotenv
import openai  # Use the old interface

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

def analyze_results(scan_results: dict):
    """
    Analyze scan results using OpenAI (old 0.28 interface)
    """
    if not openai.api_key:
        return "OpenAI API key is missing. Cannot analyze results."

    prompt = f"""
    Analyze the following web security scan results and provide detailed recommendations
    for fixing misconfigurations:

    {scan_results}
    """

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        analysis = response['choices'][0]['message']['content']
        return analysis
    except Exception as e:
        return f"AI analysis failed: {str(e)}"
