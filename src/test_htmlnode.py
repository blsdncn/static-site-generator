import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode("p", "Test", None, {"href": "https://www.boot.dev"})
        node2 = HTMLNode("p", "Test", None, {"href": "https://www.boot.dev"})
        self.assertEqual(node.props_to_html(), node2.props_to_html())
        self.assertEqual(repr(node), repr(node2))

    def test_props_to_html(self):
        node = HTMLNode("p", "Test", None, {"href": "https://www.boot.dev"})
        node2 = HTMLNode(
            "p", "Test", None, {"href": "https://www.boot.dev", "target": "_blank"}
        )
        self.assertEqual(node.props_to_html(), ' href="https://www.boot.dev"')
        self.assertEqual(
            node2.props_to_html(), ' href="https://www.boot.dev" target="_blank"'
        )

    def test_repr(self):
        node = HTMLNode("p", "Test", None, {"href": "https://www.boot.dev"})
        self.assertEqual(
            repr(node),
            "tag=p, value=Test, children=None, props={'href': 'https://www.boot.dev'}",
        )
