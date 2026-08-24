import os
import io
import json
import unittest
from PIL import Image

import app

class TestPlantDoctorAI(unittest.TestCase):
    def setUp(self):
        self.client = app.app.test_client()

    def test_01_homepage_loads(self):
        res = self.client.get('/')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Plant Doctor AI", res.data)
        print("[PASS] 1. Homepage loads with status 200")

    def test_02_api_info(self):
        res = self.client.get('/api/info')
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["classes_supported"], 39)
        self.assertTrue(data["model_loaded"])
        print(f"[PASS] 2. Model verified with 39 classes")

    def test_03_image_prediction(self):
        sample_path = "static/images/Apple_tree_leaf.jpg"
        self.assertTrue(os.path.exists(sample_path), "Sample leaf image must exist")
        with open(sample_path, 'rb') as f:
            img_bytes = f.read()

        res = self.client.post(
            '/upload/',
            data={'img': (io.BytesIO(img_bytes), 'apple_leaf.jpg')},
            headers={'Accept': 'application/json'},
            content_type='multipart/form-data'
        )
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data["success"])
        pred = data["prediction"]
        self.assertIn("Apple", pred["plant"])
        self.assertGreater(pred["confidence"], 0.0)
        self.assertIn("symptoms", pred)
        self.assertIn("treatment", pred)
        self.assertIn("prevention", pred)
        print(f"[PASS] 3. Prediction verified: {pred['display_name']} (Confidence: {pred['confidence']}%)")

    def test_04_api_predict(self):
        sample_path = "static/images/Apple_tree_leaf.jpg"
        with open(sample_path, 'rb') as f:
            img_bytes = f.read()

        res = self.client.post(
            '/api/predict',
            data={'img': (io.BytesIO(img_bytes), 'apple_leaf.jpg')},
            content_type='multipart/form-data'
        )
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data["success"])
        self.assertIn("imagepath", data)
        print("[PASS] 4. REST API /api/predict verified")

    def test_05_chat_disease_context(self):
        res = self.client.post('/chat', json={
            'message': 'How do I treat Late Blight?',
            'disease': 'Tomato___Late_blight'
        })
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data["success"])
        self.assertIn("Tomato", data["disease"])
        self.assertTrue(len(data["quick_questions"]) > 0)
        print("[PASS] 5. Chat context verified for Tomato Late Blight")

    def test_06_chat_healthy_context(self):
        res = self.client.post('/chat', json={
            'message': 'Is my plant sick?',
            'disease': 'Tomato___healthy'
        })
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data["success"])
        self.assertIn("healthy", data["response"].lower())
        print("[PASS] 6. Chat context verified for Healthy crop")

    def test_07_validation_rejects_invalid_files(self):
        res = self.client.post(
            '/upload/',
            data={'img': (io.BytesIO(b'malicious text file content'), 'hack.txt')},
            headers={'Accept': 'application/json'},
            content_type='multipart/form-data'
        )
        self.assertEqual(res.status_code, 400)
        print("[PASS] 7. Security validation rejects non-image file")

    def test_08_vision_inspect_endpoint(self):
        res = self.client.post(
            '/api/vision-inspect',
            json={'imagepath': 'static/images/Apple_tree_leaf.jpg'}
        )
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data["success"])
        self.assertIsNotNone(data["report"])
        print("[PASS] 8. Multimodal Gemini Vision AI endpoint verified successfully!")

    def test_09_cnn_offline_fallback(self):
        sample_path = "static/images/Apple_tree_leaf.jpg"
        self.assertTrue(os.path.exists(sample_path))
        
        # Temporarily clear GEMINI_API_KEY to test local CNN fallback
        saved_key = os.environ.get("GEMINI_API_KEY", "")
        try:
            os.environ["GEMINI_API_KEY"] = ""
            result = app.run_model_prediction(sample_path)
            self.assertEqual(result["ai_engine"], "Local CNN Fallback")
            self.assertIn("confidence_category", result)
            self.assertTrue(len(result["top_candidates"]) > 0)
            self.assertGreater(result["confidence"], 0.0)
            print(f"[PASS] 9. Offline CNN fallback verified: {result['display_name']} ({result['confidence']}%)")
        finally:
            os.environ["GEMINI_API_KEY"] = saved_key

    def test_10_image_quality_and_validation(self):
        sample_path = "static/images/Apple_tree_leaf.jpg"
        warnings = app.check_image_quality(sample_path)
        self.assertIsInstance(warnings, list)
        
        # Test confidence category mapping
        high_cat, _ = app.get_confidence_category(95.0)
        low_cat, low_warn = app.get_confidence_category(42.0)
        self.assertEqual(high_cat, "High Confidence")
        self.assertEqual(low_cat, "Low Confidence")
        self.assertIsNotNone(low_warn)
        print("[PASS] 10. Image quality and confidence categorization verified")

    def test_11_upload_storage_cleanup(self):
        # Run cleanup routine
        app.cleanup_old_uploads(app.UPLOAD_FOLDER, max_age_seconds=3600, max_files=50)
        self.assertTrue(os.path.exists(app.UPLOAD_FOLDER))
        print("[PASS] 11. Upload storage cleanup routine verified")

if __name__ == '__main__':
    unittest.main()
