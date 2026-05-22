import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_links(self):
        node = TextNode("This is a text node", TextType.LINK, "https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.LINK, "https://www.boot.dev")
        self.assertEqual(node, node2)

    def test_neq_urlonly(self):
        node = TextNode("This is a text node", TextType.BOLD, "test")
        node2 = TextNode("This is a text node", TextType.BOLD, "test2")
        self.assertNotEqual(node, node2)

    def test_neq_allfields(self):
        node = TextNode("This is a text", TextType.LINK, "test")
        node2 = TextNode("This is a text node", TextType.BOLD, "test2")
        self.assertNotEqual(node, node2)

    def test_neq_textonly(self):
        node = TextNode("This is a text node2", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_neq_typeonly(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)


if __name__ == "__main__":
    unittest.main()
