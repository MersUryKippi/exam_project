from django.test import TestCase, Client

class PingTest(TestCase):
    def test_ping(self):
        client = Client()
        response = client.get('/products/ping/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'status': 'ok'})