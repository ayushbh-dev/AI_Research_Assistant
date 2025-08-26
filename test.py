import os
import asyncio
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

async def ask_groq(prompt:str, api_key:str) -> str:
    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            messages=[
                {"role": "system",
                 "content": "You are a research assistant that writes detailed, well-cited research reports."},
                 {"role": "user","content": "prompt"}
            ],
            model= "llama-3.3-70b-versatile"
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Grok Api Key error: {str(e)}"
    

async def generate_report(topic:str, api_key:str) -> str:
    base_prompt = f"""Generate a detailed research report on the topic: "{topic}".

    The Report should include:
    - An introduction
    - Background and context
    - Current state of research or technology
    - Key findings or insights
    - Case studies or examples
    - Future directions or trends
    - References (evensimulated ones are okay)

    Make it suitable for academic or proffesional readers.
    """
    initial_report = await ask_groq(base_prompt, api_key)
    enhancement_prompt = f"""Here is an initial research report on "{topic}":
{initial_report}

Enhance it by:
- Adding more technical details and examples
- Improving clarity and depth
- Simulating visuals (describe charts/ infographics)
- Suggesting practical implications
- keeping academic tone

Return only the enhanced report.
"""
    
    enhanced_report = await ask_groq(enhancement_prompt,api_key)
    return enhanced_report

if __name__ == "__main__":
   topic = input("Enter Your Research Topic: ").strip()
   if not topic: 
    print("Topic is Essential.")
   elif not GROQ_API_KEY:
       print("Grok Api Key Not Found in .env file"),
   else: 
       report = asyncio.run(generate_report(topic, GROQ_API_KEY))
       print("\n=== Enhanced Research Report ===\n")
       print(report)


