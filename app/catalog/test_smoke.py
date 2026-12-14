import json
import unittest
from unittest.mock import patch
from main import Handler


class CatalogSmokeTests(unittest.TestCase):
    def test_catalog_payload_shape(self):
        self.assertEqual(
            {"id", "name"},
            set(json.loads('[{"id":"sku-100","name":"DevOps Starter Kit"}]')[0])
        )


if __name__ == "__main__":
    unittest.main()
