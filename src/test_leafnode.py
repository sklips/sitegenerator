import unittest
from leafnode import LeafNode

class TestLeafNode(unittest.TestCase):
    def test_to_html_basic(self):
        # Test basic tag rendering
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_to_html_with_props(self):
        # Test rendering with multiple properties
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com" target="_blank">Click me!</a>')

    def test_to_html_no_tag(self):
        # Test rendering raw text (tag is None)
        node = LeafNode(None, "Just some plain text.")
        self.assertEqual(node.to_html(), "Just some plain text.")

    def test_to_html_no_value_error(self):
        # Test that a ValueError is raised if value is missing
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_repr(self):
        # Test the string representation
        node = LeafNode("span", "text", {"class": "bold"})
        self.assertEqual(repr(node), "HTMLNode(span, text, {'class': 'bold'})")

if __name__ == "__main__":
    unittest.main()