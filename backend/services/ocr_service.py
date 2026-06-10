import json

from ollama import chat

from prompts.ocr_prompt import SYSTEM_PROMPT
#from backend.prompts.ocr_prompt import SYSTEM_PROMPT

def extract_document(image_path):

    response = chat(
        model="qwen2.5vl:7b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": """
Perform OCR on this document image.

Extract all visible text exactly as printed.

Return ONLY valid JSON in the required schema.
""",
                "images": [image_path]
            }
        ]
    )

    content = response["message"]["content"]

    content = (
        content.replace("```json", "")
               .replace("```", "")
               .strip()
    )

    try:
        return json.loads(content)

    except json.JSONDecodeError:

        return {
            "success": False,
            "image_type": "unknown",
            "image_data": {},
            "raw_text": content
        }