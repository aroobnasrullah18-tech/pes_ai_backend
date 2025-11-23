# model_selector.py

from anthropic import Anthropic
from openai import OpenAI
import google.generativeai as genai

import os

class ModelSelector:

    def __init__(self):
        self.anthropic = Anthropic(api_key=os.getenv("CLAUDE_API_KEY"))
        self.openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

    def choose(self, reasoning=False, fast=False, summary=False):

        if reasoning:
            return "claude"
        if fast:
            return "gpt"
        if summary:
            return "gemini"

        # default
        return "claude"

    def run(self, model_type, prompt):
        if model_type == "claude":
            response = self.anthropic.messages.create(
                model="claude-3-5-sonnet-latest",
                max_tokens=1200,
                messages=[{"role": "user", "content": prompt}]
            )
            return response["content"][0]["text"]

        if model_type == "gpt":
            response = self.openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )
            return response.choices[0].message["content"]

        if model_type == "gemini":
            model = genai.GenerativeModel("gemini-pro")
            result = model.generate_content(prompt)
            return result.text
