## Python program that generates the lines of the new items, aligned like "aia_items_list.py", and puts them in "new_items_generated.py", next to this program
import ast
import os
from urllib.request import urlopen

# Stop program if not executed from the root folder
if not os.path.exists("new_items_generator.py"):
	print("Please execute this program from its folder.")
	exit()

# Configuration
template_python = """
___ITEM_ID___ = dict(type="item", item_id="___ITEM_ID___", item_id_prefix="", item_id_suffix="", item_name="___ITEM_NAME___", parent_file="aia:collection/!/!", collection_id="!", collection_name="!", display_color=0, criteria_scoreboard_1=1, criteria_scoreboard_2=64, description="", icon_components="", item_components="")
"""
# Example of a line of aia_items_list.py: the columns of the generated lines are the ones of this line
template_tabulation = """
andesite                                        = dict(type="item",           item_id="andesite",                               item_id_prefix="",       item_id_suffix="",                        item_name="Andesite",                               parent_file="aia:collection/building/_challenge_stoneb",                           collection_id="building",         collection_name="Building",                display_color=0, criteria_scoreboard_1=1, criteria_scoreboard_2=64, description="",                       icon_components="",                                                      item_components="")
"""
# Scoreboard to add when updating the datapack from a previous version of the game, for every new item
template_scoreboard_add = """
scoreboard objectives add aia.data.item.___ITEM_ID___ dummy
"""

def read_line(line):
	# Read a line of aia_items_list.py as Python code: the variable, the column of "dict(" and every field with its value and its column
	line = line.strip()
	assignment = ast.parse(line).body[0]
	fields = [(keyword.arg, ast.get_source_segment(line, keyword.value), keyword.col_offset) for keyword in assignment.value.keywords]
	return assignment.targets[0].id, assignment.value.col_offset, fields


# Read the columns of the example: the start of "= dict(" and the start of every field
_, example_dict, example_fields = read_line(template_tabulation)
column_name = example_dict - len("= ")
column_starts = [start for _, _, start in example_fields]
_, _, template_fields = read_line(template_python)
if [name for name, _, _ in example_fields] != [name for name, _, _ in template_fields]:
	print("template_python and template_tabulation do not have the same fields.")
	exit()


def pad(text, width):
	# Fill the text with spaces up to the column, with at least one space
	return text + " " * max(1, width - len(text))


def format_line(item_id, item_name):
	# Generate the line of an item, aligned on the columns of the example
	line = template_python.replace("___ITEM_ID___", item_id).replace("___ITEM_NAME___", item_name)
	variable, _, fields = read_line(line)
	result = pad(variable, column_name) + "= dict("
	for index, (name, value, _) in enumerate(fields):
		if index < len(fields) - 1:
			# The next field must start at its column of the example: width = next start - current start
			width = column_starts[index + 1] - column_starts[index]
			result += pad(f"{name}={value},", width)
		else:
			result += f"{name}={value})"
	return result


# Download a list of items
link = "https://raw.githubusercontent.com/PixiGeko/Minecraft-generated-data/master/26/pre-releases/26.4-pre-3/custom-generated/registries/item.txt"
with urlopen(link) as response:
	blocks = [line.decode("utf-8").strip() for line in response if line.strip()]
link = "https://raw.githubusercontent.com/PixiGeko/Minecraft-generated-data/master/26/pre-releases/26.3-pre-2/custom-generated/registries/item.txt"
with urlopen(link) as response:
	former_blocks = [line.decode("utf-8").strip() for line in response if line.strip()]

# Keep only the items we want to generate
block_should_not_contains = ["command_block", "test", "spawn", "infested"]
unobtainable_blocks = [block for block in blocks if any(x in block for x in block_should_not_contains)]
blocks = [
	block for block in blocks
	if block not in former_blocks
	if block not in unobtainable_blocks
]

# Remove duplicates while keeping the original order
blocks = list(dict.fromkeys(blocks))

# Generate the line of every new item
lines = []
scoreboard_add_lines = []
for block_id in blocks:
	item_id = block_id.replace("minecraft:", "")
	item_name = item_id.replace("_", " ").title()
	print(f"Generating line for {item_name}...")
	lines.append(format_line(item_id, item_name))
	scoreboard_add_lines.append(template_scoreboard_add.strip().replace("___ITEM_ID___", item_id))

# Save the file, to copy in aia_items_list.py
generated = "\n".join(lines)
if scoreboard_add_lines:
	generated += "\n\nr\"\"\"\n" + "\n".join(scoreboard_add_lines) + "\n\"\"\""
with open("new_items_generated.py", "w", encoding="utf-8", newline="\n") as file:
	file.write(generated + "\n")

print("Done.")