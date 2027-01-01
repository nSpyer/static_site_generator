from blocktype import BlockType, block_to_block_type
from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import HTMLNode, LeafNode, ParentNode
from inline_markdown import (split_nodes_delimiter,
                            extract_markdown_images,
                            extract_markdown_links,
                            split_nodes_image,
                            split_nodes_link,
                            text_to_textnodes
)



#takes a raw markdown string as input and returns a list of "block" strings
#splits based on double newline delimiter
#strips whitespace from each block and removes empty blocks due to excessive newlines
def markdown_to_blocks(markdown: str) -> list[str]: 
    stripped_blocks = []
    raw_blocks = markdown.split('\n\n')
    for block in raw_blocks:
        stripped_block = block.strip()
        if stripped_block != "":
            stripped_blocks.append(stripped_block)
    return stripped_blocks

#assigns proper child HTMLNode objects to the block node
#takes string of text and returns a list of nodes that represent inline markdown
def text_to_children(text: string) ->list[HTMLNode]:
    pass


def markdown_to_html_node(markdown: str) -> HTMLNode:
    #split markdown into blocks
    stripped_blocks = markdown_to_blocks(markdown)
    #loop over each block
    for block in stripped_blocks:
        #determine the type of block
        block_type = block_to_block_type(block)
        #based on type of block, create a new HTMLNODE with proper data (text_node_to_html_node()
        match block_type:
            case BlockType.HEADING:
                #calculate number of octothorpes (#) from 1 - 6 to determine heading size.
                pass
            case BlockType.CODE:
                #this block should not do inline markdown parsing of its children
                #instead of using the helper function, manually make a TextNode and use
                #text_node_to_html_node here
                pass
            case BlockType.QUOTE:
                pass
            case BlockType.UNORDERED_LIST:
                pass
            case BlockType.ORDERED_LIST:
                pass
            case BlockType.PARAGRAPH:
                pass
            case _:
                raise Exception("invalid block type")

        #assign proper child HTMLNODE objects to the block node
        # make all block nodes children under a single parent HTML node
        # which should just be a div, and return it



