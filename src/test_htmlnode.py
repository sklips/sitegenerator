import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        # Test basic property conversion
        node = HTMLNode(
            "div",
            "Hello world",
            None,
            {"class": "greeting", "id": "main"}
        )
        self.assertEqual(
            node.props_to_html(),
            ' class="greeting" id="main"'
        )

    def test_values(self):
        # Test that values are assigned correctly to the object
        node = HTMLNode(
            "p",
            "This is a paragraph",
        )
        self.assertEqual(node.tag, "p")
        self.assertEqual(node.value, "This is a paragraph")
        self.assertEqual(node.children, None)
        self.assertEqual(node.props, None)

    def test_repr(self):
        # Test that the __repr__ prints what we expect
        node = HTMLNode(
            "a",
            "Click me",
            None,
            {"href": "https://www.google.com"}
        )
        expected = "HTMLNode(a, Click me, children: None, {'href': 'https://www.google.com'})"
        self.assertEqual(repr(node), expected)

    def test_to_html_error(self):
        # Verify that to_html raises NotImplementedError as intended
        node = HTMLNode("h1", "Title")
        with self.assertRaises(NotImplementedError):
            node.to_html()

if __name__ == "__main__":
    unittest.main()