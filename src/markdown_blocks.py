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
