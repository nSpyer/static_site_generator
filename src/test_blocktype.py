import unittest
from blocktype import BlockType, block_to_block_type

class TestBlockTypeConversion(unittest.TestCase):

    def test_block_to_block_type_heading(self):
        test_md = "#This is a heading."
        control = BlockType.HEADING
        test_output = block_to_block_type(test_md)
        self.assertEqual(test_output, control)

    def test_block_to_block_type_code(self):
        test_md = "```answer = 42"
        control = BlockType.CODE
        test_output = block_to_block_type(test_md)
        self.assertEqual(test_output, control)

    def test_block_to_block_type_quote(self):
        test_md = ">what did you say about me you little..."
        control = BlockType.QUOTE
        test_output = block_to_block_type(test_md)
        self.assertEqual(test_output, control)

    def test_block_to_block_type_unordered_list(self):
        test_md = "- Single Line Unordered List"
        control = BlockType.UNORDERED_LIST
        test_output = block_to_block_type(test_md)
        self.assertEqual(test_output, control)

    def test_block_to_block_type_ordered_list(self):
        test_md = "1. Single Line Ordered List"
        control = BlockType.ORDERED_LIST
        test_output = block_to_block_type(test_md)
        self.assertEqual(test_output, control)

    def test_block_to_block_type_paragraph(self):
        test_md = "The quick brown fox jumped over the lazy dog."
        control = BlockType.PARAGRAPH
        test_output = block_to_block_type(test_md)
        self.assertEqual(test_output, control)


