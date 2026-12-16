import unittest
from app import make_request

class RequestTests(unittest.TestCase):
   def test_method(self):
      self.assertEqual(make_request().method, "GET")
   def test_url(self):
      self.assertEqual(
      make_request().url, "https://example.com/health")

if __name__ ==  "__main__":
   unittest.main()
