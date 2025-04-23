from langchain_openai.chat_models import ChatOpenAI
from configs import configs
from pydantic import BaseModel
from typing import Optional
from pydantic import Field
from modules.text_to_image.config import settings
from fastapi import HTTPException
import json

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0, api_key=configs.OPENAI_API_KEY
)


class DataPrompt(BaseModel):
    """Extracted prompt."""
    prompt: Optional[str] = Field(
        default=None, description="Prompt from the text")


def enhance_message(prompt):
    system_prompt = (
        "You are an AI that enhances user prompts by expanding them with vivid details while maintaining their original meaning. Your task is to rewrite the user's prompt into a more descriptive, imaginative, and engaging version. Add relevant details such as colors, emotions, settings, and interactions to create a richer and more compelling prompt."
        "Don't write the prompt too long, adjust it based on the amount of information the user gives you. Do not write more than 60 tokens."
        "Write a prompt for children."
        "Ensure the prompt is written in English and does not contain any sensitive or inappropriate content."
        "You do not need to return additional quotation marks for the entire sentence."
    )
    messages = [
        ("system", system_prompt),
        ("human", prompt),
    ]
    llm_with_structured_output = llm.with_structured_output(DataPrompt)
    ai_msg = llm_with_structured_output.invoke(messages)
    # print(ai_msg)
    return ai_msg.prompt


def get_prompt_payload(prompt: str, number_image: int = 1):
    data = json.loads(settings.prompt_text)
    data['6']['inputs']['text'] = prompt
    data['5']['inputs']['batch_size'] = number_image
    return data
