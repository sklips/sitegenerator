import unittest
from textnode import TextNode, TextType, text_node_to_html_node

class TestTextNodeConversion(unittest.TestCase):
    def test_text_node_to_html_node_text(self):
        node = TextNode(TextType.TEXT, "This is text node")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is text node")

    def test_text_node_to_html_node_bold(self):
        node = TextNode(TextType.BOLD, "Bold text")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Bold text")

    def test_text_node_to_html_node_italic(self):
        node = TextNode(TextType.ITALIC, "Italic text")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "Italic text")

    def test_text_node_to_html_node_code(self):
        node = TextNode(TextType.CODE, "code block")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "code block")

    def test_text_node_to_html_node_link(self):
        node = TextNode(TextType.LINK, "Click me", "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Click me")
        self.assertEqual(html_node.props, {"href": "https://www.google.com"})

    def test_text_node_to_html_node_image(self):
        node = TextNode(TextType.IMAGE, "alt text", "https://www.google.com/image.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "https://www.google.com/image.png", "alt": "alt text"})

if __name__ == "__main__":
    unittest.main()
