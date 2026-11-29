import json
from io import BytesIO
from types import SimpleNamespace
from unittest.mock import patch

from django.contrib.sessions.models import Session
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import Client, TestCase
from django.utils import timezone
from PIL import Image

IMAGE_ANALYSIS = {
    "title": "Blue circle",
    "caption": "A blue circle on a white background.",
    "alt_text": "A blue circle on white.",
    "categories": ["geometry", "illustration"],
    "description": "The illustration has a blue circle.",
    "search_query": "",
}


def png_upload():
    image = BytesIO()
    Image.new("RGBA", (32, 32)).save(image, format="PNG")
    return SimpleUploadedFile("circle.png", image.getvalue(), content_type="image/png")


class OpenAIEndpointTests(TestCase):
    @patch("apps.ai.services.openai.responses.create")
    def test_chat_history_is_scoped_to_the_client_session(self, create_response):
        create_response.return_value = SimpleNamespace(status="completed", output_text="A reply")
        other_client = Client()

        self.client.post("/ai/chat/", {"prompt": "First message"}, content_type="application/json")
        response = self.client.post("/ai/chat/", {"prompt": "Follow-up"}, content_type="application/json")
        other_client.post("/ai/chat/", {"prompt": "Different visitor"}, content_type="application/json")

        self.assertEqual(response.json(), {"response": "A reply"})
        self.assertEqual(create_response.call_args_list[1].kwargs["input"], [
            {"role": "user", "content": "First message"},
            {"role": "assistant", "content": "A reply"},
            {"role": "user", "content": "Follow-up"},
        ])
        self.assertEqual(create_response.call_args_list[2].kwargs["input"], [
            {"role": "user", "content": "Different visitor"},
        ])

    @patch("apps.ai.services.openai.responses.create")
    def test_clearsessions_removes_expired_chat_sessions(self, create_response):
        create_response.return_value = SimpleNamespace(status="completed", output_text="A reply")
        active_client = Client()
        self.client.post("/api/ai/chat/", {"prompt": "Expired message"}, content_type="application/json")
        active_client.post("/api/ai/chat/", {"prompt": "Active message"}, content_type="application/json")
        expired_key = self.client.session.session_key
        active_key = active_client.session.session_key
        Session.objects.filter(session_key=expired_key).update(expire_date=timezone.now())

        call_command("clearsessions")

        self.assertFalse(Session.objects.filter(session_key=expired_key).exists())
        self.assertTrue(Session.objects.filter(session_key=active_key).exists())

    @patch("apps.ai.services.openai.responses.create")
    @patch("apps.ai.services.OPENAI_MODEL", "gpt-6.2-astra")
    @patch("apps.ai.services.OPENAI_REASONING_EFFORT", None)
    def test_model_override_uses_default_or_configured_effort(self, create_response):
        create_response.return_value = SimpleNamespace(status="completed", output_text="A reply")
        response = self.client.post("/api/ai/chat/", {"prompt": "Hello"}, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(create_response.call_args.kwargs["model"], "gpt-6.2-astra")
        self.assertNotIn("reasoning", create_response.call_args.kwargs)
        with patch("apps.ai.services.OPENAI_REASONING_EFFORT", "low"):
            response = self.client.post("/api/ai/chat/", {"prompt": "Follow-up"}, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(create_response.call_args.kwargs["reasoning"], {"effort": "low"})

    @patch("apps.ai.services.openai.responses.create")
    def test_chat_returns_partial_text_at_the_output_limit(self, create_response):
        create_response.return_value = SimpleNamespace(
            status="incomplete",
            output_text="Beginning of the answer",
            incomplete_details=SimpleNamespace(reason="max_output_tokens"),
        )
        response = self.client.post("/api/ai/chat/", {"prompt": "Long answer"}, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()["response"],
            "Beginning of the answer\n\n*Response truncated at the output limit.*",
        )

    @patch("apps.ai.services.openai.responses.create")
    def test_analyzer_requests_structured_output_for_png_uploads(self, create_response):
        create_response.return_value = SimpleNamespace(status="completed", output_text=json.dumps(IMAGE_ANALYSIS))
        response = self.client.post("/api/ai/analyze-image/", {"image": png_upload()})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), IMAGE_ANALYSIS)
        request_options = create_response.call_args.kwargs
        self.assertEqual(request_options["text"]["format"]["type"], "json_schema")
        self.assertTrue(request_options["text"]["format"]["strict"])
        self.assertFalse(request_options["store"])
        self.assertTrue(request_options["input"][0]["content"][1]["image_url"].startswith("data:image/jpeg;base64,"))

    @patch("apps.ai.services.openai.responses.create")
    def test_analyzer_rejects_incomplete_json(self, create_response):
        create_response.return_value = SimpleNamespace(
            status="incomplete",
            output_text=json.dumps(IMAGE_ANALYSIS),
            incomplete_details=SimpleNamespace(reason="max_output_tokens"),
        )
        response = self.client.post("/api/ai/analyze-image/", {"image": png_upload()})
        self.assertEqual(response.status_code, 502)
