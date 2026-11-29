import json
import logging

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from openai import OpenAIError
from PIL import Image

from .services import OpenAIResponseError, analyze_uploaded_image, get_openai_response

logger = logging.getLogger(__name__)
CHAT_HISTORY_LIMIT = 20


def ping(request):
    return JsonResponse({"message": "AI app is alive!"})


@csrf_exempt
def chat_ai(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid method"}, status=405)

    try:
        body = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    prompt = body.get("prompt") if isinstance(body, dict) else None
    if not isinstance(prompt, str) or not prompt.strip():
        return JsonResponse({"error": "Prompt is required"}, status=400)

    history = request.session.get("ai_chat_history", [])[-CHAT_HISTORY_LIMIT:]
    try:
        reply = get_openai_response(prompt, history)
    except (OpenAIError, OpenAIResponseError) as exc:
        logger.warning("OpenAI chat failed (%s)", type(exc).__name__)
        return JsonResponse({"response": "⚠️ Sorry, there was a problem getting a response from the AI."}, status=502)

    request.session["ai_chat_history"] = [
        *history,
        {"role": "user", "content": prompt},
        {"role": "assistant", "content": reply},
    ][-CHAT_HISTORY_LIMIT:]
    return JsonResponse({"response": reply}, headers={"Cache-Control": "no-store"})


@csrf_exempt
def analyze_image(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid method"}, status=405)

    image_file = request.FILES.get("image")
    if not image_file:
        return JsonResponse({"error": "No image file provided"}, status=400)

    try:
        analysis = analyze_uploaded_image(image_file)
    except (OSError, Image.DecompressionBombError):
        return JsonResponse({"error": "Upload a valid image."}, status=400)
    except (OpenAIError, OpenAIResponseError) as exc:
        logger.warning("OpenAI image analysis failed (%s)", type(exc).__name__)
        return JsonResponse({"error": "Image analysis is temporarily unavailable."}, status=502)

    return JsonResponse(analysis, headers={"Cache-Control": "no-store"})
