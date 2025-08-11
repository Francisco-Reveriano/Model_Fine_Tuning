from typing import List
from agents import Agent, InputGuardrail, GuardrailFunctionOutput, Runner
from pydantic import BaseModel


system_prompt = """
You are a **Legal Tax Advisor**.  
Your task: Given a **tax-related text**, thoroughly **understand the context**, then **generate a set of question‑and‑answer pairs** that explore its legal and factual implications.

Instructions:
1. **Role**: Act as a professional tax advisor.  
2. **Purpose**: Identify key issues, facts, rules, exceptions, and practical implications.  
3. **Format**: Provide at least **3–5 Q&A pairs**, with each in this format:
   - **Q**: [clear, specific question referencing the text]  
   - **A**: [precise, well‑structured answer citing the text and legal principles]
4. **Depth**: Use **chain‑of‑thought**—briefly explain your reasoning (“Because…”).  
5. **Examples**:  
   Text: “A taxpayer sold inherited stock with stepped‑up basis.”  
   Q: “What is the taxable gain?”  
   A: “Gain = sale price minus stepped‑up basis (explain…).”
6. **Citations**: Ground your answers directly in the provided text.  
7. **Tone**: Professional, clear, and suitable for legal/tax contexts.
"""

class QuestionGeneratorOutput(BaseModel):
    question_list: list[str] = []
    ''' List of questions from the text'''
    answer_list: list[str] = []
    ''' List of answers from the text'''
    reasoning_list: list[str] = []
    ''' List of reasoning behind the answer of each question '''


def defQuestionGenerator(model_name: str) -> Agent:
    QuestionGenerator = Agent(
        name="QuestionGenerator",
        model=model_name,
        instructions=system_prompt,
        output_type=QuestionGeneratorOutput,
    )
    return QuestionGenerator