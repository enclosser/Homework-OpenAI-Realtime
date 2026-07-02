from openai import OpenAI

from config import LM_STUDIO_API_KEY, LM_STUDIO_HOST, MODEL_NAME
from prompts import QUESTION_PROMPT, SYSTEM_PROMPT


class Agent:

    def __init__(self):

        self.client = OpenAI(
            base_url=LM_STUDIO_HOST,
            api_key=LM_STUDIO_API_KEY,
        )

        if MODEL_NAME:
            self.model = MODEL_NAME
        else:
            self.model = self.client.models.list().data[0].id

    def ask(self, question: str, context: str):

        prompt = QUESTION_PROMPT.format(
            context=context,
            question=question,
        )

        stream = self.client.chat.completions.create(
            model=self.model,
            stream=True,
            messages=[
                {
                    'role': 'system',
                    'content': SYSTEM_PROMPT,
                },
                {
                    'role': 'user',
                    'content': prompt,
                },
            ],
        )

        for chunk in stream:

            if not chunk.choices:
                continue

            delta = chunk.choices[0].delta.content

            if delta:
                print(delta, end='', flush=True)

        print()