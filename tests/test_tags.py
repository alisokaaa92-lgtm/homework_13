import unittest
from tags import normalize_tag


class TagTests(unittest.TestCase):
    def test_uppercase(self):
        self.assertEqual(normalize_tag("PYTHON"), "python")

    def test_ready_tag(self):
        self.assertEqual(normalize_tag("git"), "git")

    def test_spaces_around_tag(self):
        tag = normalize_tag(" \tPython  Tags \n")
        self.assertEqual(tag, "python  tags")

    def test_blank_tag(self):
        with self.assertRaises(ValueError):
            normalize_tag(" \t\n ")
