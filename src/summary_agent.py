from typing import List
from agents import Agent, InputGuardrail, GuardrailFunctionOutput, Runner
from pydantic import BaseModel

summary_generator_system_prompt = '''
Your job is to generate a detailed summary of the provided text. Make sure the summary is clear and concise but still informative as possible.
'''

context_generator_system_prompt = '''
Your job is to combine a precise chunk to an overall document summary. Keep the overall document structure but add more details to the chunk and how it relates to the overall document.  
'''

def defSummaryGenerator(model_name: str) -> Agent:
    SummaryGenerator = Agent(
        name="QuestionGenerator",
        model=model_name,
        instructions=summary_generator_system_prompt,
    )
    return SummaryGenerator


def defContextSummaryGenerator(model_name: str) -> Agent:
    ContextSummaryGenerator = Agent(
        name="ContextSummaryGenerator",
        model=model_name,
        instructions=context_generator_system_prompt,
    )
    return ContextSummaryGenerator