from enum import Enum

#represents the type of block the markdown is
class BlockType(Enum):
    PARAGRAPH = "paragraph"# if no other conditions are met, the block is a normal paragraph
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

# takes single block of markdown text and returns the BlockType
def block_to_block_type(markdown: str) -> BlockType:
    if markdown.startswith("#"):
        return BlockType.HEADING
    if markdown.startswith("```"):
        return BlockType.CODE
    if markdown.startswith(">"):
        return BlockType.QUOTE
    if markdown.startswith("-"):
        return BlockType.UNORDERED_LIST
    #ordered list must increment by one each line, and the number must be followed by a period
    if markdown.startswith("1."):
        split_markdown = markdown.split("\n")
        for i in range(len(split_markdown)):
            if split_markdown[i].startswith(f"{i + 1}."):
                return BlockType.ORDERED_LIST
   # if no other conditions are met, the block is a normal paragraph
    return BlockType.PARAGRAPH

