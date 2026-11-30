import unittest
from app import create_app


class FlaskAppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app({"TESTING": True})
        self.client = self.app.test_client()

    def test_index_returns_html(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Flask Starter Application", response.data)

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["status"], "ok")
        self.assertIn("timestamp", payload)

    def test_list_and_create_items(self):
        list_resp = self.client.get("/api/items")
        self.assertEqual(list_resp.status_code, 200)
        initial_count = len(list_resp.get_json()["items"])

        create_resp = self.client.post(
            "/api/items",
            json={"title": "Write tests"},
        )
        self.assertEqual(create_resp.status_code, 201)
        created = create_resp.get_json()
        self.assertEqual(created["title"], "Write tests")
        self.assertFalse(created["completed"])

        after_resp = self.client.get("/api/items")
        self.assertEqual(len(after_resp.get_json()["items"]), initial_count + 1)

    def test_create_item_requires_title(self):
        response = self.client.post("/api/items", json={"title": "   "})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.get_json())


if __name__ == "__main__":
    unittest.main()
