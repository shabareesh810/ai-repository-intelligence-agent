import os

import google.generativeai as genai
from dotenv import load_dotenv

from config import MODEL_NAME
from prompts.review_prompt import build_review_prompt


class ReviewAgent:

    def __init__(self):

        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env")

        genai.configure(api_key=api_key)

        self.model = genai.GenerativeModel(MODEL_NAME)

    def review_repository(self, repository_context):

        prompt = build_review_prompt(repository_context)

        try:

            print("\n🤖 Sending Repository Context to Gemini...\n")

            response = self.model.generate_content(prompt)

            print("✅ Repository Analysis Completed.\n")

            return {
                "status": "Success",
                "analysis": response.text
            }

        except Exception as e:

            return {
                "status": "Failed",
                "error": str(e)
            }