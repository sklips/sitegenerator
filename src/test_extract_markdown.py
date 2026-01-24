import unittest
from functions import extract_markdown_images, extract_markdown_links

class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and ![another](https://i.imgur.com/3elNhQu.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png"), ("another", "https://i.imgur.com/3elNhQu.png")], matches)

    def test_extract_markdown_images_none(self):
        matches = extract_markdown_images("This text has no images.")
        self.assertListEqual([], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a [link](https://www.google.com) and [another](https://www.google.com)"
        )
        self.assertListEqual([("link", "https://www.google.com"), ("another", "https://www.google.com")], matches)

    def test_extract_markdown_links_none(self):
        matches = extract_markdown_links("This text has no links.")
        self.assertListEqual([], matches)

    def test_extract_markdown_links_excludes_images(self):
        matches = extract_markdown_links(
            "This is text with a [link](https://www.google.com) and an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("link", "https://www.google.com")], matches)




if __name__ == "__main__":
    unittest.main()
