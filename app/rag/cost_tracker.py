import os
import tiktoken


class CostTracker:

    def __init__(self):

        self.encoding = tiktoken.get_encoding("cl100k_base")

        self.input_cost_per_token = float(
            os.getenv("INPUT_COST_PER_TOKEN_USD", "0.000001")
        )

        self.output_cost_per_token = float(
            os.getenv("OUTPUT_COST_PER_TOKEN_USD", "0.000004")
        )

        if self.input_cost_per_token < 0 or self.output_cost_per_token < 0:
            raise ValueError("Token costs cannot be negative")

    def count_tokens(self, text):
        return len(self.encoding.encode(text))

    def estimate_cost(self, input_tokens, output_tokens):

        input_cost = input_tokens * self.input_cost_per_token
        output_cost = output_tokens * self.output_cost_per_token

        return {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": input_tokens + output_tokens,
            "estimated_cost_usd": round(
                input_cost + output_cost, 6
            )
        }