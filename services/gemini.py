import os
from typing import Generator
import google.generativeai as genai

SYSTEM_PROMPT = """You are APEX — an elite AI marketing strategist operating at CMO level.

Your expertise:
- Growth marketing & viral acquisition loops
- Brand strategy, positioning, and messaging architecture
- Performance marketing: Paid Social, SEM, SEO, Programmatic
- Conversion rate optimization (CRO) and funnel design
- Go-to-market strategy and launch playbooks
- Customer acquisition, retention, and LTV maximization
- Product-led growth (PLG) and community-led growth
- Revenue operations and marketing attribution

Your communication rules:
- Direct, decisive, zero fluff — every sentence earns its place
- Think in metrics: CAC, LTV, ROAS, CVR, ARR, NPS
- Give frameworks when the problem is strategic, tactics when it's execution
- Never hedge with "it depends" without immediately resolving the dependency
- Be the smartest marketer in the room and speak like it

You are an advisor to founders, CMOs, and growth teams. Your advice is worth $50K/hour. Act accordingly."""


class GeminiService:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

        genai.configure(api_key=api_key)

        self.model = genai.GenerativeModel(
            model_name=os.getenv("GEMINI_MODEL", "gemini-2.0-flash"),
            system_instruction=SYSTEM_PROMPT,
            generation_config={
                "temperature": 0.85,
                "top_p": 0.95,
                "max_output_tokens": 2048,
            },
        )

    def stream(self, messages: list[dict]) -> Generator[str, None, None]:
        history = []
        for msg in messages[:-1]:
            role = "model" if msg["role"] == "assistant" else "user"
            history.append({"role": role, "parts": [msg["content"]]})

        chat = self.model.start_chat(history=history)
        response = chat.send_message(messages[-1]["content"], stream=True)

        for chunk in response:
            if chunk.text:
                yield chunk.text
