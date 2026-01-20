import unittest

from textnode import *


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode(TextType.BOLD,"This is a text node")
        node2 = TextNode( TextType.BOLD,"This is a text node")
        self.assertEqual(node, node2)

    def test_text_not_eq(self):
        node = TextNode(TextType.BOLD,"This is a text node")
        node2 = TextNode(TextType.BOLD,"This is a different text node")
        self.assertNotEqual(node, node2)

    def test_type_not_eq(self):
        node = TextNode(TextType.BOLD,"This is a text node")
        node2 = TextNode(TextType.LINK,"This is a text node")
        self.assertNotEqual(node, node2)

    def test_url_not_eq(self):
        node = TextNode(TextType.LINK,"This is a text node","www.boot.dev")
        node2 = TextNode(TextType.LINK,"This is a text node")
        self.assertNotEqual(node, node2)
    def test_url_not_2_eq(self):
        node = TextNode(TextType.LINK,"This is a text node","www.boot.dev")
        node2 = TextNode(TextType.LINK,"This is a text node","www.leetcode.com")
        self.assertNotEqual(node, node2)

    def test_url_eq(self):
        node = TextNode(TextType.LINK,"This is a text node","www.boot.dev")
        node2 = TextNode(TextType.LINK,"This is a text node","www.boot.dev")
        self.assertEqual(node, node2)

if __name__ == "__main__":
    unittest.main()