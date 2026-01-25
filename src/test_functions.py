import unittest
from textnode import TextNode, TextType
from functions import split_nodes_delimiter, split_nodes_image, split_nodes_link

class TestFunctions(unittest.TestCase):
    def test_split_nodes_delimiter(self):
        node = TextNode(TextType.TEXT, "This is text with a `code block` word")
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        expected = [
            TextNode(TextType.TEXT, "This is text with a "),
            TextNode(TextType.CODE, "code block"),
            TextNode(TextType.TEXT, " word"),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_nodes_delimiter_multiple(self):
        node = TextNode(TextType.TEXT, "This is **bold** and this is **also bold**")
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode(TextType.TEXT, "This is "),
            TextNode(TextType.BOLD, "bold"),
            TextNode(TextType.TEXT, " and this is "),
            TextNode(TextType.BOLD, "also bold"),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_nodes_delimiter_none(self):
        node = TextNode(TextType.TEXT, "No delimiter here")
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        expected = [
            TextNode(TextType.TEXT, "No delimiter here"),
        ]
        self.assertEqual(new_nodes, expected)

    def test_delim_bold(self):
        node = TextNode(TextType.TEXT, "This is text with a **bolded** word")
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode(TextType.TEXT, "This is text with a "),
                TextNode(TextType.BOLD, "bolded"),
                TextNode(TextType.TEXT, " word"),
            ],
            new_nodes,
        )

    def test_delim_bold_double(self):
        node = TextNode(TextType.TEXT, "This is text with a **bolded** word and **another**")
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode(TextType.TEXT, "This is text with a "),
                TextNode(TextType.BOLD, "bolded"),
                TextNode(TextType.TEXT, " word and "),
                TextNode(TextType.BOLD, "another"),
            ],
            new_nodes,
        )

    def test_delim_bold_multiword(self):
        node = TextNode(TextType.TEXT, "This is text with a **bolded word** and another")
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode(TextType.TEXT, "This is text with a "),
                TextNode(TextType.BOLD, "bolded word"),
                TextNode(TextType.TEXT, " and another"),
            ],
            new_nodes,
        )

    def test_delim_italic(self):
        node = TextNode(TextType.TEXT, "This is text with an *italic* word")
        new_nodes = split_nodes_delimiter([node], "*", TextType.ITALIC)
        self.assertListEqual(
            [
                TextNode(TextType.TEXT, "This is text with an "),
                TextNode(TextType.ITALIC, "italic"),
                TextNode(TextType.TEXT, " word"),
            ],
            new_nodes,
        )

    def test_delim_code(self):
        node = TextNode(TextType.TEXT, "This is text with a `code block` word")
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertListEqual(
            [
                TextNode(TextType.TEXT, "This is text with a "),
                TextNode(TextType.CODE, "code block"),
                TextNode(TextType.TEXT, " word"),
            ],
            new_nodes,
        )

    def test_unclosed_delimiter(self):
        node = TextNode(TextType.TEXT, "This is text with an unclosed **bold word")
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_split_image(self):
        node = TextNode(
            TextType.TEXT,
            "This is text with an image ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)",
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode(TextType.TEXT, "This is text with an image "),
                TextNode(TextType.IMAGE, "rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                TextNode(TextType.TEXT, " and "),
                TextNode(TextType.IMAGE, "obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
            new_nodes,
        )

    def test_split_image_single(self):
        node = TextNode(
            TextType.TEXT,
            "![image](https://www.example.com/image.png)",
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode(TextType.IMAGE, "image", "https://www.example.com/image.png"),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            TextType.TEXT,
            "This is text with a link [to boot dev](https://www.boot.dev) and [to google](https://www.google.com)",
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode(TextType.TEXT, "This is text with a link "),
                TextNode(TextType.LINK, "to boot dev", "https://www.boot.dev"),
                TextNode(TextType.TEXT, " and "),
                TextNode(TextType.LINK, "to google", "https://www.google.com"),
            ],
            new_nodes,
        )

    def test_split_images(self):
        node = TextNode(
            TextType.TEXT,
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode(TextType.TEXT,"This is text with an "),
                TextNode(TextType.IMAGE,"image",  "https://i.imgur.com/zjjcJKZ.png"),
                TextNode( TextType.TEXT," and another "),
                TextNode(
                    TextType.IMAGE,"second image",  "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )



if __name__ == "__main__":
    unittest.main()
