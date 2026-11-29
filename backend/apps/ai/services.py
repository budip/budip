import base64
import json
import logging
import os
from io import BytesIO

import openai
from django.conf import settings
from PIL import Image, ImageOps

from .price_finder import fetch_prices_from_stores

logger = logging.getLogger(__name__)

openai.api_key = settings.OPENAI_API_KEY
openai.max_retries = 0
DEFAULT_OPENAI_MODEL = "gpt-6-luna"
OPENAI_MODEL = os.getenv("OPENAI_MODEL") or DEFAULT_OPENAI_MODEL
OPENAI_REASONING_EFFORT = os.getenv("OPENAI_REASONING_EFFORT")

CHAT_INSTRUCTIONS = "You are a helpful assistant. Format all responses in Markdown unless instructed otherwise."
IMAGE_INSTRUCTIONS = (
    "Give the image a short title, a one-line caption, descriptive alt text, "
    "2–4 category keywords, and a natural description of 1–3 paragraphs. "
    "If the image shows a recognizable product, supply a shopping search query. "
    "Otherwise, use an empty search query."
)
IMAGE_ANALYSIS_FORMAT = {
    "type": "json_schema",
    "name": "image_analysis",
    "strict": True,
    "schema": {
        "type": "object",
        "properties": {
            "title": {"type": "string"},
            "caption": {"type": "string"},
            "alt_text": {"type": "string"},
            "categories": {"type": "array", "items": {"type": "string"}},
            "description": {"type": "string"},
            "search_query": {"type": "string"},
        },
        "required": ["title", "caption", "alt_text", "categories", "description", "search_query"],
        "additionalProperties": False,
    },
}
BUYABLE_CATEGORIES = {
    "electronics", "appliances", "furniture", "clothing", "tools", "sports",
    "household", "toys", "home decor", "garden", "office supplies",
}


class OpenAIResponseError(Exception):
    """The model did not return usable output."""


def request_openai_output(*, input, max_output_tokens, allow_truncated=False, **options):
    effort = OPENAI_REASONING_EFFORT
    if not effort and OPENAI_MODEL == DEFAULT_OPENAI_MODEL:
        effort = "none"
    if effort:
        options["reasoning"] = {"effort": effort}

    response = openai.responses.create(
        model=OPENAI_MODEL,
        input=input,
        max_output_tokens=max_output_tokens,
        store=False,
        timeout=20,
        **options,
    )
    output = response.output_text.strip()
    if output and response.status == "completed":
        return output
    if (
        output
        and allow_truncated
        and response.status == "incomplete"
        and getattr(response.incomplete_details, "reason", None) == "max_output_tokens"
    ):
        return output + "\n\n*Response truncated at the output limit.*"
    raise OpenAIResponseError("The model returned no usable answer.")


def analyze_uploaded_image(uploaded_file):
    with Image.open(uploaded_file) as image:
        image = ImageOps.exif_transpose(image).convert("RGB")
        image.thumbnail((1024, 1024), Image.Resampling.LANCZOS)
        buffer = BytesIO()
        image.save(buffer, format="JPEG", quality=85)

    image_data = base64.b64encode(buffer.getvalue()).decode("ascii")
    output = request_openai_output(
        input=[{
            "role": "user",
            "content": [
                {"type": "input_text", "text": IMAGE_INSTRUCTIONS},
                {"type": "input_image", "image_url": f"data:image/jpeg;base64,{image_data}", "detail": "auto"},
            ],
        }],
        text={"format": IMAGE_ANALYSIS_FORMAT},
        max_output_tokens=800,
    )
    try:
        analysis = json.loads(output)
    except json.JSONDecodeError as exc:
        raise OpenAIResponseError("The model returned an invalid image analysis.") from exc

    search_query = analysis["search_query"]
    if search_query and any(category.lower() in BUYABLE_CATEGORIES for category in analysis["categories"]):
        analysis["prices"] = fetch_prices_from_stores(search_query)

    return analysis


def get_openai_response(prompt, history=()):
    return request_openai_output(
        input=[*history, {"role": "user", "content": prompt}],
        instructions=CHAT_INSTRUCTIONS,
        max_output_tokens=1600,
        allow_truncated=True,
    )
