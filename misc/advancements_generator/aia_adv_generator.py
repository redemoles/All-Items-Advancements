## Python program that generates every advancement and function of the AIA datapack from "aia_items_list.py" and puts them in the "aia" folder of the datapack (and in the "generated" folder next to this program)
import ast
import json
import os
import re
import shutil
from collections import defaultdict

# Stop program if not executed from the root folder
if not os.path.exists("aia_adv_generator.py"):
	print("Please execute this program from its folder.")
	exit()

# Folder "aia" of the datapack, where the files are generated (this folder is never deleted)
output_folder = "../../data/aia"
if not os.path.isdir(output_folder):
	print(f"The folder of the datapack was not found: {output_folder}")
	exit()

# Also write a copy of every file in the "generated" folder next to this program (replaced at every launch)
write_generated = True

# Folders where the previous files are kept: the generated files are written, but no other file is deleted
keep_folders = ["function/advancement", "function/advancement/login"]  # contain other functions (main.mcfunction...), which are not generated

# Remove the folders of collections that are not generated anymore (collection renamed or removed), with their files
clean_obsolete_folders = True

# Namespace of the datapack, replaced in every parent_file of the list
namespace = "aia"

# Folder of the collection that contains the collections (the collection of "_root_01").
main_folder = "aia"

# The list of items must be next to this program
items_list_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "aia_items_list.py")

# Configuration
## Advancement of an item (every collection except Enchantements and the collection of the collections)
template_item_advancement = """{
	"display": {
		"icon": {
			"id": "minecraft:___ICON_ID___"___ICON_COMPONENTS___
		},
		"title": {
			"text": "___ITEM_NAME___",
			"color": "#FFFFFF"
		},
		"description": {
			"text": "___DESCRIPTION___",
			"color": "#FFFFFF"
		},
		"frame": "task",
		"show_toast": false,
		"announce_to_chat": false,
		"hidden": false
	},
	"criteria": {
		"requirement": {
			"trigger": "minecraft:inventory_changed",
			"conditions": {
				"items": [
					{
						"items": [
							"minecraft:___ITEM_ID___"
						]___ITEM_COMPONENTS___,
						"count": {
							"min": ___CRITERIA_SCOREBOARD_1___
						}
					}
				]
			}
		}
	},
	"parent": "___PARENT_FILE___",
	"rewards": {
		"function": "aia:advancement/item/___ITEM_KEY___"
	}
}
"""

## Components of the icon, added after "id" only when the item has some
template_icon_components = """,
			"components": ___COMPONENTS___"""

## Components of an item, added between "items" and "count" only when the item has some
template_item_components = """,
						"components": ___COMPONENTS___"""

## Advancement of an item of the Enchantements collection
template_enchantment_advancement = """{
	"display": {
		"icon": {
			"id": "minecraft:written_book"
		},
		"title": {
			"text": "___ITEM_NAME___",
			"color": "#FFFFFF"
		},
		"description": {
			"text": "",
			"color": "#FFFFFF"
		},
		"frame": "task",
		"show_toast": false,
		"announce_to_chat": false,
		"hidden": false
	},
	"criteria": {
		"enchantments": {
			"trigger": "minecraft:inventory_changed",
			"conditions": {
				"items": [
					{
						"predicates": {
							"minecraft:enchantments": [
								{
									"enchantments": "___ENCHANTMENT_NAME___",
									"levels": ___ENCHANTMENT_LEVEL___
								}
							]
						}
					}
				]
			}
		},
		"stored_enchantments": {
			"trigger": "minecraft:inventory_changed",
			"conditions": {
				"items": [
					{
						"predicates": {
							"minecraft:stored_enchantments": [
								{
									"enchantments": "___ENCHANTMENT_NAME___",
									"levels": ___ENCHANTMENT_LEVEL___
								}
							]
						}
					}
				]
			}
		}
	},
	"parent": "___PARENT_FILE___",
	"requirements": [
		[
			"enchantments",
			"stored_enchantments"
		]
	],
	"rewards": {
		"function": "aia:advancement/item/___ITEM_KEY___"
	}
}
"""

## Advancement of a collection, in the collection of the collections (obtained when every item of the collection is obtained)
template_collection_advancement = """{
	"display": {
		"icon": {
			"id": "minecraft:___ICON_ID___"
		},
		"title": {
			"text": "___COLLECTION_NAME___",
			"color": "#3FE7FF",
			"bold": true
		},
		"description": {
			"text": "",
			"color": "#FFFFFF"
		},
		"frame": "goal",
		"show_toast": false,
		"announce_to_chat": false,
		"hidden": false
	},
	"parent": "___PARENT_FILE___",
	"rewards": {
		"function": "aia:advancement/collection/___COLLECTION_ID___"
	},
	"criteria": {
		___ITEM_CRITERIA___
	}
}
"""

## Advancement of a line
template_line_advancement = """{
	"criteria": {
		"gamemode": {
			"trigger": "minecraft:location"
		}
	},
	"parent": "___PARENT_FILE___"
}
"""

## Advancement of a fake item (hidden barrier)
template_fake_item_advancement = """{
	"display": {
		"icon": {
			"id": "minecraft:barrier"
		},
		"title": {
			"text": "",
			"color": "#FFFFFF"
		},
		"description": {
			"text": "",
			"color": "#FFFFFF"
		},
		"frame": "task",
		"show_toast": false,
		"announce_to_chat": false,
		"hidden": true
	},
	"criteria": {
		"gamemode": {
			"trigger": "minecraft:impossible"
		}
	},
	"parent": "___PARENT_FILE___"
}
"""

## Advancement of a fake challenge (impossible, without display)
template_fake_challenge_advancement = """{
	"criteria": {
		"gamemode": {
			"trigger": "minecraft:impossible"
		}
	},
	"parent": "___PARENT_FILE___"
}
"""

## Criterion of a challenge, of a collection or of a root: one line per item (or per sub-challenge) required
template_item_criterion = """"___ITEM_KEY___": {
	"trigger": "minecraft:location",
	"conditions": {
		"player": {
			"type": "minecraft:entity_properties",
			"entity": "this",
			"predicate": {
				"type_specific/player": {
					"advancements": {
						"aia:collection/___COLLECTION_FOLDER___/___ITEM_KEY___": true
					}
				}
			}
		}
	}
}"""

## Challenge
template_challenge_advancement = """{
	"display": {
		"icon": {
			"id": "minecraft:___ICON_ID___"
		},
		"title": {
			"text": "___TITLE___",
			"color": "#3FE7FF"
		},
		"description": {
			"text": "",
			"color": "#FFFFFF"
		},
		"frame": "challenge",
		"show_toast": false,
		"announce_to_chat": false,
		"hidden": false
	},
	"criteria": {
		___ITEM_CRITERIA___
	},
	"parent": "___PARENT_FILE___"
}
"""

## Root of every collection (_root_02 and more)
template_root_advancement = """{
	"display": {
		"icon": {
			"id": "minecraft:___ICON_ID___"
		},
		"title": {
			"text": "___COLLECTION_NAME___",
			"color": "#3FE7FF",
			"bold": true
		},
		"description": {
			"text": "",
			"color": "green"
		},
		"background": "___BACKGROUND___",
		"frame": "challenge",
		"show_toast": false,
		"announce_to_chat": false,
		"hidden": false
	},
	"criteria": {
		___ITEM_CRITERIA___
	}
}
"""

## Root of the collections (_root_01): same file, with another color and every item as criteria
template_root_01_advancement = template_root_advancement.replace('"color": "#3FE7FF",\n\t\t\t"bold": true', '"color": "#FFE73F",\n\t\t\t"bold": true')

## Functions
template_item_function = """
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"___DESCRIPTION___", item_name:"___ITEM_NAME___", item_id:"___ITEM_KEY___", collection_name:"___COLLECTION_NAME___", collection_id:"___COLLECTION_ID___"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/___COLLECTION_ID___/___ITEM_KEY___
"""
template_collection_function = """
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {item_name:"___COLLECTION_NAME___", item_id:"___COLLECTION_ID___", description:"", collection_name:"___COLLECTION_NAME___", collection_id:"___COLLECTION_ID___"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:collection with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/___ADVANCEMENT_PATH___
"""
template_reconnection_header = """
#> aia:advancement/login/collection/___FILE_ID___
#
# @within\t\t\t___WITHIN___
#
#
# @description\t\tListe des items à actualiser
#
"""
template_reconnection_item_line = "execute if entity @p[tag=aia.temp,advancements={aia:collection/___COLLECTION_ID___/___ITEM_KEY___=false}] if score @s aia.data.item.___ITEM_KEY___ matches 1 run advancement grant @p[tag=aia.temp] only aia:collection/___COLLECTION_ID___/___ITEM_KEY___"
template_reconnection_tab_line = "execute unless score @s aia.data.collection.___COLLECTION_ID___.count = @p[tag=aia.temp] aia.data.collection.___COLLECTION_ID___.count run function aia:advancement/login/collection/___FILE_ID___"
template_reconnection_count_line = "scoreboard players operation @p[tag=aia.temp] aia.data.collection.___COLLECTION_ID___.count = @s aia.data.collection.___COLLECTION_ID___.count"
template_adv_check_header = """
#> aia:advancement/login/adv_check
#
# @within\t\t\taia:advancement/login/main
#
#
# @description\t\tListe des collections à actualiser
#
"""
template_adv_check_end = "scoreboard players operation @p[tag=aia.temp] aia.score.inv = @s aia.score.inv"
template_adv_bypass_check_header = """
#> aia:advancement/login/adv_bypass_check
#
# @within\t\t\taia:admin/restore_player_advancement
#
#
# @description\t\tListe des collections à actualiser
#
"""
template_adv_bypass_check_line = "function aia:advancement/login/collection/___COLLECTION_ID___"
template_reset_header = """
#> aia:advancement/reset
#
# @within\t\t\taia:admin/reset_game
#
#
# @description\t\t
#

## This commands will cause a lag spike for the player, so this function is disabled for the moment
return fail
"""
template_reset_line = "advancement revoke @s from aia:collection/___ROOT_FILE___"
template_scoreboard_add_header = """
#> aia:advancement/scoreboard/add
#
# @within\t\t\t
#
#
# @description\t\tCréation des objectifs par item et collection
#
"""
template_scoreboard_add_max_header = """
# Texte - Nombre d'items en jeu et nombre d'items par collection
scoreboard players set #max_item_count aia.data.temp ___TOTAL_ITEM_COUNT___
"""
template_scoreboard_add_color_header = """
# Texte - Couleur d'item dans le chat
"""
template_scoreboard_add_item = "scoreboard objectives add aia.data.item.___ITEM_KEY___ dummy"
template_scoreboard_add_collection = "scoreboard objectives add aia.data.collection.___COLLECTION_ID___.count dummy"
template_scoreboard_add_finished = "scoreboard objectives add aia.data.collection.___COLLECTION_ID___.finished dummy"
template_scoreboard_add_max = "scoreboard players set #max aia.data.collection.___COLLECTION_ID___.count ___COLLECTION_COUNT___"
template_scoreboard_add_color = "scoreboard players set #___ITEM_KEY___ aia.item.color ___DISPLAY_COLOR___"
template_scoreboard_add_multi_tab = "scoreboard players set #multi_tab aia.data.collection.___COLLECTION_ID___.count 1"


def escape(text):
	# Make a text safe inside a JSON or SNBT string
	return json.dumps(str(text), ensure_ascii=False)[1:-1]


def fill(template, **values):
	# Replace every ___KEY___ of the template by its value
	for key, value in values.items():
		template = template.replace(f"___{key.upper()}___", str(value))
	return template


def save(path, content):
	# The file is written at the end, once the folders are cleaned (path relative to the output folder)
	files[path] = content


# Read every line of data of aia_items_list.py (key -> data), in the order of the list.
# The file is read as text and not imported: with an import, a variable name used twice in the list (an item and the icon of a collection, for example) keeps only the last line.
game_version = None  # version of Minecraft written in the list ("game_version = dict(version=...)"), which has no "type"
entries = {}
variable_names = {}  # key of entries -> variable name in the list (the key differs from it only when the name is used several times)
with open(items_list_path, encoding="utf-8") as items_list_file:
	items_list_tree = ast.parse(items_list_file.read())
for node in items_list_tree.body:
	if not (isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)):
		continue
	call = node.value
	if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name) and call.func.id == "dict" and not call.args and all(keyword.arg for keyword in call.keywords)):
		continue
	data = {keyword.arg: ast.literal_eval(keyword.value) for keyword in call.keywords}
	if node.targets[0].id == "game_version":
		game_version = str(data["version"])
		continue
	if not isinstance(data.get("type"), str):
		continue
	variable_name = node.targets[0].id
	key, number = variable_name, 1
	while key in entries:
		number += 1
		key = f"{variable_name}#{number}"
	if number > 1:
		print(f"Note: the name '{variable_name}' is used {number} times in aia_items_list.py (line {node.lineno}), every line is kept.")
	entries[key] = data
	variable_names[key] = variable_name

# The name of a collection is written only in its root: every other line without "collection_name" takes the one of the root that has the same "collection_id"
root_names = {data["collection_id"]: data["collection_name"] for data in entries.values() if data["type"] == "root"}
for name, data in entries.items():
	if "collection_name" not in data:
		if data.get("collection_id") not in root_names:
			raise SystemExit(f"ERROR: the line '{variable_names[name]}' of aia_items_list.py has no collection_name and no root has its collection_id ({data.get('collection_id')!r})")
		data["collection_name"] = root_names[data["collection_id"]]
position = {name: index for index, name in enumerate(entries)}

# Collection of the collections: the one of "_root_01". The other collections are numbered by their root (_root_02, _root_03...)
main_collection = next(data["collection_id"] for data in entries.values() if data["type"] == "root" and data["root_id"].startswith("_root_01"))
main_root = next(data for data in entries.values() if data["type"] == "root" and data["root_id"].startswith("_root_01"))
roots = sorted((data for data in entries.values() if data["type"] == "root" and not data["root_id"].startswith("_root_01")), key=lambda data: data["root_id"])
root_numbers = {data["collection_id"]: re.match(r"_root_(\d+)", data["root_id"]).group(1) for data in roots}
real_collections = [data["collection_id"] for data in roots]

# A collection split in several tabs ("colored_blocks_1", "colored_blocks_2") is also one collection ("colored_blocks")
tabs = defaultdict(list)
for collection_id in real_collections:
	match = re.match(r"^(.+)_\d+$", collection_id)
	if match:
		tabs[match.group(1)].append(collection_id)
tabs = {group_id: tab_ids for group_id, tab_ids in tabs.items() if len(tab_ids) > 1}
for group_id, tab_ids in tabs.items():
	root_numbers[group_id] = root_numbers[tab_ids[0]]

# Collections in the order of the roots, the tabs being grouped: [(id, [collections])]
groups = []
for collection_id in real_collections:
	group_id = next((base for base, tab_ids in tabs.items() if collection_id in tab_ids), collection_id)
	if group_id not in [group[0] for group in groups]:
		groups.append((group_id, tabs.get(group_id, [collection_id])))


def collection_folder(collection_id):
	# The collection of the collections is the folder main_folder
	return main_folder if collection_id == main_collection else collection_id


def item_identifier(data):
	# Prefixes and suffixes are separated from the item id only when present.
	prefix = data.get("item_id_prefix", "")
	suffix = data.get("item_id_suffix", "")
	return f"{prefix + '_' if prefix else ''}{data['item_id']}{'_' + suffix if suffix else ''}"


def main_group(data):
	# Collection that an entry of the collection of the collections belongs to: "colored_blocks_1" and "colored_blocks_2" are both "colored_blocks"
	return next((group_id for group_id, tab_ids in tabs.items() if data["item_id"] in tab_ids), data["item_id"])


def main_file(data):
	# File of a collection in the collection of the collections: "02_woods" (number of its root, then its id, without the number of its tab)
	identifier = item_identifier(data) if main_group(data) == data["item_id"] else main_group(data)
	number = root_numbers.get(main_group(data))
	return identifier if re.match(r"^\d+_", identifier) or not number else f"{number}_{identifier}"


def root_file(data):
	# File of a root: "_root_02_woods"
	folder = collection_folder(data["collection_id"])
	return data["root_id"] if data["root_id"].endswith("_" + folder) else f"{data['root_id']}_{folder}"


def advancement_path(name):
	# Path of the advancement inside aia:collection/ (without .json)
	data = entries[name]
	folder = collection_folder(data["collection_id"])
	if data["type"] == "root":
		return root_file(data)
	if data["type"] == "item":
		return f"{folder}/{main_file(data) if data['collection_id'] == main_collection else item_identifier(data)}"
	# line, fake_item, fake_challenge and challenge: "building_challenge_bricks" -> "building/_challenge_bricks"
	return f"{folder}/_{variable_names[name][len(data['collection_id']) + 1:]}"


def list_path(name):
	# Path of the advancement as the list of items names it (before the renames of advancement_path)
	data = entries[name]
	if data["type"] == "root":
		return data["root_id"]
	if data["type"] == "item":
		return f"{data['collection_id']}/{item_identifier(data)}"
	return f"{data['collection_id']}/_{variable_names[name][len(data['collection_id']) + 1:]}"


renamed = {list_path(name): advancement_path(name) for name in entries}
for name, data in entries.items():
	if data["type"] == "item" and data["collection_id"] == main_collection:
		renamed.setdefault(f"{main_collection}/{main_group(data)}", advancement_path(name))


def resolve_parent(parent_file):
	# Parent of an advancement in the datapack: namespace "aia", collection of the collections and roots renamed
	path = parent_file.split(":", 1)[-1].removeprefix("collection/")
	if path in renamed:
		path = renamed[path]
	elif path.startswith(main_collection + "/"):
		path = main_folder + path[len(main_collection):]
	return f"{namespace}:collection/{path}"


# Link every advancement to its children, to know which items belong to a challenge
children = defaultdict(list)
for name, data in entries.items():
	if "parent_file" in data:
		children[resolve_parent(data["parent_file"])].append(name)


def components_text(components, template, depth):
	# Components as a JSON object, or nothing when there are none (depth = number of tabs of the "components" line)
	if not components:
		return ""
	if isinstance(components, str):
		components = '{"' + components + '"}'
	else:
		# One line per value, indented with tabs
		components = json.dumps(components, ensure_ascii=False, indent="\t").replace("\n", "\n" + "\t" * depth)
	return fill(template, components=components)


def challenge_content(name):
	# Items (or sub-challenges when there is no item) placed after a challenge, until the next challenge
	items, challenges = [], []
	stack = list(children[f"{namespace}:collection/{advancement_path(name)}"])
	while stack:
		child = stack.pop()
		if entries[child]["type"] == "challenge":
			challenges.append(child)
			continue
		if entries[child]["type"] == "item":
			items.append(child)
		stack.extend(children[f"{namespace}:collection/{advancement_path(child)}"])
	return sorted(items or challenges, key=position.get)


def criteria_text(criteria):
	# Indent every criterion like the template (the first line is already indented by the template)
	indented = ["\n".join("\t\t" + line for line in criterion.split("\n")) for criterion in criteria]
	return ",\n".join(indented).lstrip("\t")


def item_criterion(name):
	# Criterion of an item: the key is the file of the item, in the folder of its collection
	data = entries[name]
	return fill(template_item_criterion, item_key=advancement_path(name).split("/")[1], collection_folder=collection_folder(data["collection_id"]))


def collections_of(group_id):
	# Collections of a collection of the collections: "colored_blocks" is "colored_blocks_1" and "colored_blocks_2" (any collection split in numbers)
	return dict(groups).get(group_id, [group_id])


# Icon of every collection (used by the collections of the collections)
root_icons = {data["collection_id"]: data["icon_id"] for data in entries.values() if data["type"] == "root"}
root_icons.update({group_id: root_icons[tab_ids[0]] for group_id, tab_ids in tabs.items()})

# A collection split in several numbers has a single advancement: the entry named like the group, or else the first of its numbers
representatives = {}
for name, data in entries.items():
	if data["type"] == "item" and data["collection_id"] == main_collection:
		group_id = main_group(data)
		if group_id not in representatives or data["item_id"] == group_id:
			representatives[group_id] = name

files = {}
reconnection_lines = defaultdict(list)
collection_counts = defaultdict(int)
scoreboard_color_lines = []
collection_names = {}
enchantment_keys = []
plain_keys = []
component_groups = {}

# Generate the advancements for every line of data
for name, data in entries.items():
	data_type = data["type"]
	path = advancement_path(name)
	if data_type == "item" and data["collection_id"] == main_collection and representatives[main_group(data)] != name:
		continue  # another number of the same collection: already in the advancement of the group
	print(f"Generating {data_type} {path}...")

	collection_id = data["collection_id"]
	collection_name = escape(data["collection_name"])
	parent_file = resolve_parent(data["parent_file"]) if "parent_file" in data else ""

	if data_type == "item":
		item_id = data["item_id"]
		item_key = item_identifier(data)
		item_name = escape(data["item_name"])

		if collection_id == main_collection:
			# Collection of the collections: obtained when every item of the collection (of all its numbers) is obtained
			group_id = main_group(data)
			criteria = [
				item_criterion(other)
				for tab_id in collections_of(group_id)
				for other in entries
				if entries[other]["type"] == "item" and entries[other]["collection_id"] == tab_id
			]
			group_name = data["item_name"] if group_id == item_id else re.sub(r"\s*\d+$", "", data["item_name"])
			collection_names[group_id] = group_name
			advancement = fill(template_collection_advancement, icon_id=root_icons.get(group_id, group_id), collection_name=escape(group_name), collection_id=group_id, parent_file=parent_file, item_criteria=criteria_text(criteria))
		else:
			if "enchantment_name" in data:
				advancement = fill(template_enchantment_advancement, item_name=item_name, item_key=item_key, parent_file=parent_file, enchantment_name=data["enchantment_name"], enchantment_level=data["enchantment_level"])
				enchantment_keys.append(item_key)
			else:
				advancement = fill(
					template_item_advancement,
					icon_id=item_id,
					item_name=item_name,
					description=escape(data.get("description", "")),
					item_id=item_id,
					item_key=item_key,
					icon_components=components_text(data.get("icon_components", ""), template_icon_components, 3),
					item_components=components_text(data.get("item_components", ""), template_item_components, 6),
					parent_file=parent_file,
					criteria_scoreboard_1=data["criteria_scoreboard_1"],
				)
				components = data.get("item_components", "")
				if components:
					component_groups.setdefault(tuple(components) if isinstance(components, dict) else (components,), []).append(item_key)
				else:
					plain_keys.append(item_key)

			collection_counts[collection_id] += 1
			function = fill(template_item_function, description=escape(data.get("description", "")), item_name=item_name, item_key=item_key, collection_name=collection_name, collection_id=collection_id)
			save(f"function/advancement/item/{item_key}.mcfunction", function)
			reconnection_lines[collection_id].append(fill(template_reconnection_item_line, collection_id=collection_id, item_key=item_key))
			if data["display_color"] != 0:
				scoreboard_color_lines.append((item_key, fill(template_scoreboard_add_color, item_key=item_key, display_color=data["display_color"])))

	elif data_type == "line":
		advancement = fill(template_line_advancement, parent_file=parent_file)

	elif data_type == "fake_item":
		advancement = fill(template_fake_item_advancement, parent_file=parent_file)

	elif data_type == "fake_challenge":
		advancement = fill(template_fake_challenge_advancement, parent_file=parent_file)

	elif data_type == "challenge":
		criteria = [item_criterion(child) for child in challenge_content(name)]
		advancement = fill(template_challenge_advancement, icon_id=data["icon_id"], title=escape(data["title"]), parent_file=parent_file, item_criteria=criteria_text(criteria))

	elif data_type == "root":
		if data["root_id"].startswith("_root_01"):
			# One criterion per item of every collection (the collections of the collections are not items)
			criteria = [
				item_criterion(other)
				for other in entries
				if entries[other]["type"] == "item" and entries[other]["collection_id"] != main_collection
			]
			template = template_root_01_advancement
		else:
			criteria = [
				item_criterion(other)
				for other in entries
				if entries[other]["type"] == "item" and entries[other]["collection_id"] == collection_id
			]
			template = template_root_advancement
		advancement = fill(template, icon_id=data["icon_id"], collection_name=collection_name, background=data["background"], item_criteria=criteria_text(criteria))

	else:
		print(f"Unknown type '{data_type}' for {name}, skipped.")
		continue

	save(f"advancement/collection/{path}.json", advancement)

# Name of a collection of the collections: the name of its collection in the list, or the name of its tabs without their number
for group_id, tab_ids in tabs.items():
	if group_id not in collection_names:
		first_tab = next(data for data in entries.values() if data["type"] == "root" and data["collection_id"] == tab_ids[0])
		collection_names[group_id] = re.sub(r"\s*\d+$", "", first_tab["collection_name"])
for group_id, tab_ids in groups:
	if group_id not in collection_names:
		collection_names[group_id] = next(data["collection_name"] for data in entries.values() if data["type"] == "root" and data["collection_id"] == group_id)


def collection_advancement(group_id):
	# Path of the advancement of a collection of the collections: "aia/02_woods"
	for name, data in entries.items():
		if data["type"] == "item" and data["collection_id"] == main_collection and main_group(data) == group_id:
			return advancement_path(name)
	return f"{main_folder}/{root_numbers[group_id]}_{group_id}"


# Functions of the collections
for group_id, tab_ids in groups:
	print(f"Generating collection {group_id}...")
	function = fill(template_collection_function, collection_name=escape(collection_names[group_id]), collection_id=group_id, advancement_path=collection_advancement(group_id))
	save(f"function/advancement/collection/{group_id}.mcfunction", function)

# Reconnection of a player: the items of every collection, then its count
for group_id, tab_ids in groups:
	for collection_id in tab_ids:
		within = f"aia:advancement/login/collection/{group_id}_root" if group_id in tabs else "aia:advancement/login/adv_check"
		file = fill(template_reconnection_header, file_id=collection_id, within=within) + "\n"
		file += "\n".join(reconnection_lines[collection_id]) + "\n\n"
		file += fill(template_reconnection_count_line, collection_id=collection_id) + "\n"
		save(f"function/advancement/login/collection/{collection_id}.mcfunction", file)
	if group_id in tabs:
		# Collection split in several tabs: its file calls every tab, then updates its own count
		file = fill(template_reconnection_header, file_id=f"{group_id}_root", within="aia:advancement/login/adv_check") + "\n"
		file += "\n".join(fill(template_reconnection_tab_line, collection_id=tab_id, file_id=tab_id) for tab_id in tab_ids) + "\n\n"
		file += fill(template_reconnection_count_line, collection_id=group_id) + "\n"
		save(f"function/advancement/login/collection/{group_id}_root.mcfunction", file)

adv_check_lines = [
	fill(template_reconnection_tab_line, collection_id=group_id, file_id=f"{group_id}_root" if group_id in tabs else group_id)
	for group_id, tab_ids in groups
]
save("function/advancement/login/adv_check.mcfunction", template_adv_check_header + "\n" + "\n".join(adv_check_lines + [template_adv_check_end]) + "\n")
adv_bypass_check_lines = [fill(template_adv_bypass_check_line, collection_id=collection_id) for collection_id in real_collections]
save("function/advancement/login/adv_bypass_check.mcfunction", template_adv_bypass_check_header + "\n" + "\n".join(adv_bypass_check_lines) + "\n")

# Reset of the advancements of a player: one line per root
reset_lines = [fill(template_reset_line, root_file=root_file(root)) for root in [main_root] + roots]
save("function/advancement/reset.mcfunction", template_reset_header + "\n".join(reset_lines) + "\n")

# Scoreboards: the items (without components, then the enchantments, then every kind of components), then the collections, their number of items, the colors and the tabs
for group_id, tab_ids in tabs.items():
	collection_counts[group_id] = sum(collection_counts[tab_id] for tab_id in tab_ids)
collection_ids = sorted(set(real_collections) | {group_id for group_id, _ in groups})


def block(template, keys):
	return "\n".join(fill(template, item_key=key, collection_id=key) for key in keys)


scoreboard_add = [block(template_scoreboard_add_item, sorted(plain_keys))]
scoreboard_add.append(block(template_scoreboard_add_item, enchantment_keys))
scoreboard_add += [block(template_scoreboard_add_item, keys) for keys in component_groups.values()]
scoreboard_add.append(block(template_scoreboard_add_collection, collection_ids))
scoreboard_add.append(block(template_scoreboard_add_finished, sorted(real_collections)))
total_item_count = sum(collection_counts[collection_id] for collection_id in real_collections)
scoreboard_add.append(fill(template_scoreboard_add_max_header, total_item_count=total_item_count).lstrip("\n") + "\n".join(
	fill(template_scoreboard_add_max, collection_id=collection_id, collection_count=collection_counts[collection_id])
	for collection_id in collection_ids
))
if scoreboard_color_lines:
	scoreboard_add.append(template_scoreboard_add_color_header.lstrip("\n") + "\n".join(line for _, line in sorted(scoreboard_color_lines)))
scoreboard_add.append(block(template_scoreboard_add_multi_tab, sorted(tab_id for tab_ids in tabs.values() for tab_id in tab_ids)))
save("function/advancement/scoreboard/add.mcfunction", template_scoreboard_add_header + "\n" + "\n\n".join(part for part in scoreboard_add if part) + "\n")

# Check that every parent and every criterion points to an advancement that exists
advancement_ids = {f"{namespace}:collection/{path[len('advancement/collection/'):-len('.json')]}" for path in files if path.startswith("advancement/collection/")}
missing = defaultdict(list)
duplicate_keys = []
for path, content in files.items():
	if not path.startswith("advancement/collection/"):
		continue
	advancement = json.loads(content, object_pairs_hook=lambda pairs: dict(pairs) if len({key for key, _ in pairs}) == len(pairs) else duplicate_keys.append(path) or dict(pairs))
	references = [advancement["parent"]] if "parent" in advancement else []
	for criterion in advancement["criteria"].values():
		predicate = criterion.get("conditions", {}).get("player", {}).get("predicate", {}).get("type_specific/player", {})
		references += list(predicate.get("advancements", {}))
	for reference in references:
		if reference and reference not in advancement_ids:
			missing[reference].append(path)
for path in sorted(set(duplicate_keys)):
	print(f"WARNING: {path} has two criteria with the same name")
for reference, paths in missing.items():
	print(f"WARNING: {reference} does not exist (used by {paths[0]}{' and ' + str(len(paths) - 1) + ' more' if len(paths) > 1 else ''})")

# Remove the folders of the collections that are not generated anymore
if clean_obsolete_folders:
	collections_path = os.path.join(output_folder, "advancement", "collection")
	generated_folders = {os.path.dirname(path) for path in files}
	if os.path.isdir(collections_path):
		for name in sorted(os.listdir(collections_path)):
			if os.path.isdir(os.path.join(collections_path, name)) and f"advancement/collection/{name}" not in generated_folders:
				print(f"Removing obsolete folder advancement/collection/{name}...")
				shutil.rmtree(os.path.join(collections_path, name))

# Replace the last folder of every path so obsolete files are removed: the files of each folder are deleted, never the output folder
folders = sorted({os.path.dirname(path) for path in files})
for folder in folders:
	folder_path = os.path.join(output_folder, folder)
	if folder in keep_folders:
		continue
	if os.path.isdir(folder_path):
		for name in os.listdir(folder_path):
			if os.path.isfile(os.path.join(folder_path, name)):
				if f"{folder}/{name}" not in files:
					print(f"Removing obsolete file {folder}/{name}...")
				os.remove(os.path.join(folder_path, name))

# Write the files
for path, content in files.items():
	os.makedirs(os.path.dirname(os.path.join(output_folder, path)), exist_ok=True)
	with open(os.path.join(output_folder, path), "w", encoding="utf-8", newline="\n") as file:
		file.write(content)

# Write the copy in the "generated" folder, replaced entirely so obsolete files are removed
if write_generated:
	if os.path.exists("generated"):
		shutil.rmtree("generated")
	for path, content in files.items():
		os.makedirs(os.path.dirname(os.path.join("generated", path)), exist_ok=True)
		with open(os.path.join("generated", path), "w", encoding="utf-8", newline="\n") as file:
			file.write(content)

# Game version: the version of Minecraft written as "MC 26.3" in pack.mcmeta and in aia:text/load.mcfunction is replaced only when it differs from the "game_version" of the list (the other numbers of these files, like the version of the datapack, are not modified)
game_version_files = [
	os.path.normpath(os.path.join(output_folder, "..", "..", "pack.mcmeta")),
	os.path.normpath(os.path.join(output_folder, "function", "text", "load.mcfunction")),
]
if game_version is not None:
	for path in game_version_files:
		if not os.path.isfile(path):
			print(f"WARNING: {path} was not found, the game version is not written in it")
			continue
		with open(path, encoding="utf-8", newline="") as file:
			content = file.read()
		new_content, count = re.subn(r'("text"\s*:\s*"MC )[^"]*(")', lambda match: match.group(1) + game_version + match.group(2), content)
		if count == 0:
			print(f"WARNING: no text \"MC ...\" was found in {path}, the game version is not written in it")
		elif new_content != content:
			with open(path, "w", encoding="utf-8", newline="") as file:
				file.write(new_content)
			print(f"Game version {game_version} written in {path}")

print("Done.")