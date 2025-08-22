import openai
import os
from dotenv import load_dotenv

load_dotenv()

class AIService:
    def __init__(self):
        # Configure for OpenRouter - NEW VERSION
        api_key = os.getenv("OPENROUTER_API_KEY")
        base_url = os.getenv("OPENAI_API_BASE", "https://openrouter.ai/api/v1")
        
        print(f"API Key found: {'Yes' if api_key else 'No'}")
        print(f"Base URL: {base_url}")
        
        self.client = openai.OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        self.model = os.getenv("OPENAI_MODEL", "openai/gpt-oss-20b:free")
        print(f"Using model: {self.model}")
    
    async def generate_standup_summary(self, updates):
        prompt = f"""
        You are an AI Scrum Master. Create a brief daily standup summary.
        
        Team Updates:
        {updates}
        
        Format the summary as:
        **Yesterday's Achievements:**
        - [list accomplishments]
        
        **Today's Plans:**
        - [list planned work]
        
        **Blockers & Issues:**
        - [list any problems]
        
        Keep it concise and professional.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful AI Scrum Master."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            return f"Error generating summary: {str(e)}"

ai_service = AIService()