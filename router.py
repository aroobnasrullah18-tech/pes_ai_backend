# router.py

import json
import os
from model_selector import ModelSelector

class AgentRouter:

    def __init__(self):
        self.selector = ModelSelector()

    def load_json(self, file_name):
        with open(f"agents/{file_name}", "r", encoding="utf-8") as f:
            return json.load(f)

    def merge_prompts(self, domain, user_message):
        master = self.load_json("master.json")
        domain_prompt = self.load_json(f"{domain}.json")

        final_prompt = f"""
You are the PES AI agent system.

MASTER RULES:
{json.dumps(master, indent=2)}

DOMAIN RULES ({domain.upper()}):
{json.dumps(domain_prompt, indent=2)}

USER REQUEST:
{user_message}

Generate the final answer strictly following MASTER + DOMAIN rules.
"""

        return final_prompt

    def run_agent(self, domain, message):
        prompt = self.merge_prompts(domain, message)

        # choose model based on complexity
        if len(message) > 200:
            model_type = self.selector.choose(reasoning=True)
        else:
            model_type = self.selector.choose(fast=True)

        response = self.selector.run(model_type, prompt)
        return response
