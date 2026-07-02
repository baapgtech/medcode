"""
llm.py

Lightweight LLM wrapper for medical coding POC

Supports:
- Rule-based fallback
- Optional OpenAI integration
"""

import os


class LLM:

    def __init__(self):

        self.use_openai = False

        self.api_key = os.getenv("OPENAI_API_KEY")

        if self.api_key:
            try:
                from openai import OpenAI
                self.client = OpenAI()
                self.use_openai = True
            except Exception:
                self.use_openai = False

    # -----------------------------------------------------

    def generate(self, prompt: str) -> str:

        # -------------------------------
        # OpenAI mode (optional)
        # -------------------------------
        if self.use_openai:

            response = self.client.chat.completions.create(

                model="gpt-4o-mini",

                messages=[

                    {"role": "system", "content": "You are a medical coding assistant."},

                    {"role": "user", "content": prompt}

                ]

            )

            return response.choices[0].message.content

        # -------------------------------
        # fallback mode (POC deterministic)
        # -------------------------------

        return f"[MOCK LLM RESPONSE]\n{prompt[:500]}"