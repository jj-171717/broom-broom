import unittest
from finish import apply_finish, paint_texture


class PaintTests(unittest.TestCase):
    def setUp(self):
        primitive = {"attributes": {"TEXCOORD_0": 0}, "material": 0}
        self.scene = {
            "meshes": [{"primitives": [primitive]}],
            "materials": [{"name": "paint", "pbrMetallicRoughness": {}}],
            "bufferViews": [],
            "buffers": [{"byteLength": 4}],
        }

    def test_texture_keeps_geometry(self):
        result = apply_finish(self.scene, b"mesh", "paint")
        self.assertEqual(result[:4], b"mesh")
        self.assertEqual(result[4:12], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(self.scene["bufferViews"][0]["byteLength"], len(paint_texture()))
        self.assertEqual(len(result) % 4, 0)
        self.assertEqual(self.scene["buffers"][0]["byteLength"], len(result))

    def test_no_uv_rejected(self):
        self.scene["meshes"][0]["primitives"][0]["attributes"].clear()
        with self.assertRaises(ValueError):
            apply_finish(self.scene, b"mesh", "paint")

    def test_missing_paint_rejected(self):
        with self.assertRaises(ValueError):
            apply_finish(self.scene, b"mesh", "unassigned")


if __name__ == "__main__":
    unittest.main()
