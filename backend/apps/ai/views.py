import os
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .services import get_openai_response, analyze_uploaded_image
from .classifier.classifier_utils import load_model, predict
from .classifier.image_utils import preprocess_image

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pt')
CLASS_NAMES = ['cat', 'dog']

model = None
def get_model():
    global model
    if model is None:
        model = load_model(MODEL_PATH, num_classes=len(CLASS_NAMES))
    return model

def ping(request):
    return JsonResponse({'message': 'AI app is alive!'})


@csrf_exempt
def chat_ai(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid method"}, status=405)

    try:
        body = json.loads(request.body)
        prompt = body.get("prompt", "")
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)

    if not prompt:
        return JsonResponse({"error": "Prompt is required"}, status=400)

    response = get_openai_response(prompt)
    return JsonResponse({"response": response})


@csrf_exempt
def analyze_image(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid method"}, status=405)

    image_file = request.FILES.get("image")
    if not image_file:
        return JsonResponse({"error": "No image file provided"}, status=400)

    parsed_reply = analyze_uploaded_image(image_file)
    return JsonResponse(parsed_reply)


@csrf_exempt
@require_POST
def classify_image(request):
    model = get_model()
    
    image_file = request.FILES.get("image")
    if not image_file:
        return JsonResponse({'error': 'No image provided'}, status=400)

    image_tensor = preprocess_image(image_file.read())
    prediction = predict(model, image_tensor, class_names=CLASS_NAMES)
    return JsonResponse({'prediction': prediction})