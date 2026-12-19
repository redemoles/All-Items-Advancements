# ──────────────────────────────────────────────────────────────────────────────
#  RÈGLES GÉNÉRALES
# ──────────────────────────────────────────────────────────────────────────────
#  - À chaque fois qu'un item_id_prefix est présent, il doit être suivi du caractère "_"
#  - À chaque fois qu'un item_id_suffix est présent, il doit être précédé du caractère "_"
#  - Les items peuvent ne pas posséder l'un de ces 2 arguments. Ajouter le caractère "_" aurait de graves conséquences
#  - Dans "icon" et dans "items", l'item s'écrit "minecraft:{item_id}"
#  - La collection des collections est le dossier "aia". Ses fichiers sont numérotés : 02_woods, 03_tools...
#  - Une collection divisée en plusieurs numéros (colored_blocks_1, colored_blocks_2) est aussi une collection (colored_blocks) qui rassemble tous ses numéros
#    Toute catégorie dont l'id se termine par _1, _2, _3... est concernée : colored_blocks aujourd'hui, les autres si elles sont divisées un jour
#  - Dans la liste des items, collection_name n'est écrit que dans les lignes type="root". Les autres lignes (items, lignes, défis...) n'en ont pas : elles prennent le collection_name du root qui a le même collection_id
#  - La version du jeu est écrite une seule fois, dans la liste des items : game_version = dict(version="26.3"). À chaque lancement, le générateur la reprend dans pack.mcmeta et dans aia:function/text/load.mcfunction (voir la section 9)

# ──────────────────────────────────────────────────────────────────────────────
#  VARIABLES
# ──────────────────────────────────────────────────────────────────────────────
#  {item_id}  {item_id_prefix}  {item_id_suffix}   id de l'item, préfixe et suffixe (voir règles ci-dessus)
#  {item_name}  {description}                      nom et description de l'item
#  {parent_file}                                   advancement parent
#  {criteria_scoreboard_1}                         quantité minimale du critère "requirement"
#  {icon_components}  {item_components}            components de l'icône et de l'item (voir les modèles d'item)
#  {enchantment_name}  {enchantment_level}         enchantement et niveau (collection Enchantment)
#  {collection_id}  {collection_name}              id et nom de la collection (un numéro : colored_blocks_1) ; le nom est celui du _root (voir règles ci-dessus)
#  {collection_group}                              id de la collection sans son numéro (colored_blocks pour colored_blocks_1 et colored_blocks_2), pour le fichier aia/{number}_{collection_group} ; égal à {collection_id} si la collection n'est pas divisée
#  {collection_count}                              nombre d'items d'une collection
#  {icon_id}  {title}  {background}  {root_id}     icône, titre, fond et id des challenges et des _root
#  {item_criteria}                                 liste des critères, un par item (ou par advancement) requis
#  {game_version}                                  version du jeu, écrite dans la liste (game_version = dict(version=...))

# ──────────────────────────────────────────────────────────────────────────────
#  SOMMAIRE
# ──────────────────────────────────────────────────────────────────────────────
#  1. ADVANCEMENTS                     aia:advancement/collection/*
#  2. FONCTION D'ITEM                  aia:function/advancement/item/*
#  3. FONCTION DE COLLECTION           aia:function/advancement/collection/*
#  4. RECONNEXION - collection         aia:function/advancement/login/collection/*
#  5. RECONNEXION - adv_check          aia:function/advancement/login/adv_check
#  6. RECONNEXION - adv_bypass_check   aia:function/advancement/login/adv_bypass_check
#  7. SCOREBOARD - add                 aia:function/advancement/scoreboard/add
#  9. VERSION DU JEU                   pack.mcmeta et aia:function/text/load.mcfunction (fichiers existants, non générés)


################################################################################
###  1. ADVANCEMENTS
###      aia:advancement/collection/*
################################################################################


## ── 1.1  Chaque item n'étant pas de la collection Enchantment ni de la collection des collections ──
# Fichier : aia:advancement/collection/{collection_id}/{item_id_prefix}_{item_id}_{item_id_suffix}
r"""
{
	"display": {
		"icon": {
			"id": "minecraft:{item_id}"
		},
		"title": {
			"text": "{item_name}",
			"color": "#FFFFFF"
		},
		"description": {
			"text": "{description}",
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
							"minecraft:{item_id}"
						],
						"count": {
							"min": {criteria_scoreboard_1}
						}
					}
				]
			}
		}
	},
	"parent": "{parent_file}",
	"rewards": {
		"function": "aia:advancement/item/{item_id_prefix}{item_id}{item_id_suffix}"
	}
}
"""
# Components à intégrer dans "icon" après "id" uniquement lorsque le critère components est rempli. Ajouter la tabulation manquante
r"""
,"components": {"{icon_components}"}
"""

# Components à intégrer entre "items" et "count" uniquement lorsque le critère components est rempli. Ajouter la tabulation manquante
r"""
,"components": {"{item_components}"}
"""

## ── 1.2  Chaque item de la Collection Enchantment ───────────────────────────
# Fichier : aia:advancement/collection/enchantments/{item_id_prefix}_{item_id}_{item_id_suffix}
r"""
{
	"display": {
		"icon": {
			"id": "minecraft:written_book"
		},
		"title": {
			"text": "{item_name}",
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
									"enchantments": "{enchantment_name}",
									"levels": {enchantment_level}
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
									"enchantments": "{enchantment_name}",
									"levels": {enchantment_level}
								}
							]
						}
					}
				]
			}
		}
	},
	"parent": "{parent_file}",
	"requirements": [
		[
			"enchantments",
			"stored_enchantments"
		]
	],
	"rewards": {
		"function": "aia:advancement/item/{item_id_prefix}{item_id}{item_id_suffix}"
	}
}
"""

## ── 1.3  Chaque collection, dans la collection des collections (dossier aia) ──
# Chaque item de la collection. Les items de tous les numéros d'une même collection sont rassemblés dans le même advancement :
# colored_blocks_1 puis colored_blocks_2 dans l'advancement de colored_blocks (idem pour toute collection divisée en {collection_group}_1, _2, _3...)
# Une collection non divisée a ses propres items uniquement
# Fichier : aia:advancement/collection/aia/{number}_{collection_group}
r"""
"{item_id_prefix}{item_id}{item_id_suffix}": {
	"trigger": "minecraft:location",
	"conditions": {
		"player": {
			"type": "minecraft:entity_properties",
			"entity": "this",
			"predicate": {
				"type_specific/player": {
					"advancements": {
						"aia:collection/{collection_id}/{item_id_prefix}{item_id}{item_id_suffix}": true
					}
				}
			}
		}
	}
}
"""

# Chaque collection ({number} = numéro de son _root, celui du premier numéro pour une collection divisée : 02_woods, 07_colored_blocks...)
r"""
{
	"display": {
		"icon": {
			"id": "minecraft:{icon_id}"
		},
		"title": {
			"text": "{collection_name}",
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
	"parent": "{parent_file}",
	"rewards": {
		"function": "aia:advancement/collection/{collection_id}"
	},
	"criteria": {
        {item_criteria}
    }
}
"""

## ── 1.4  Ligne, Challenge et Fake Challenge ─────────────────────────────────
# Ligne
r"""
{
	"criteria": {
		"gamemode": {
			"trigger": "minecraft:location"
		}
	},
	"parent": "{parent_file}"
}
"""

# Challenge
r"""
{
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
	"parent": "{parent_file}"
}
"""

# Fake Challenge
r"""
{
	"criteria": {
		"gamemode": {
			"trigger": "minecraft:impossible"
		}
	},
	"parent": "{parent_file}"
}
"""

## ── 1.5  Challenge ──────────────────────────────────────────────────────────
# Chaque item
r"""
"{item_id_prefix}{item_id}{item_id_suffix}": {
	"trigger": "minecraft:location",
	"conditions": {
		"player": {
			"type": "minecraft:entity_properties",
			"entity": "this",
			"predicate": {
				"type_specific/player": {
					"advancements": {
						"aia:collection/{collection_id}/{item_id_prefix}{item_id}{item_id_suffix}": true
					}
				}
			}
		}
	}
}
"""

# Fichier challenge
# Fichier : aia:advancement/collection/{collection_id}/_challenge_...
r"""
{
	"display": {
		"icon": {
			"id": "minecraft:{icon_id}"
		},
		"title": {
			"text": "{title}",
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
        {item_criteria}
	},
	"parent": "{parent_file}"
}
"""

## ── 1.6  _root supérieur à 01 ───────────────────────────────────────────────
# Chaque item
r"""
"{item_id_prefix}{item_id}{item_id_suffix}": {
	"trigger": "minecraft:location",
	"conditions": {
		"player": {
			"type": "minecraft:entity_properties",
			"entity": "this",
			"predicate": {
				"type_specific/player": {
					"advancements": {
						"aia:collection/{collection_id}/{item_id_prefix}{item_id}{item_id_suffix}": true
					}
				}
			}
		}
	}
}
"""

# Fichier _root
# Fichier : aia:advancement/collection/{root_id}_{collection_id}   (par exemple _root_02_woods)
r"""
{
	"display": {
		"icon": {
			"id": "minecraft:{icon_id}"
		},
		"title": {
			"text": "{collection_name}",
			"color": "#3FE7FF",
			"bold": true
		},
		"description": {
			"text": "",
			"color": "green"
		},
		"background": "{background}",
		"frame": "challenge",
		"show_toast": false,
		"announce_to_chat": false,
		"hidden": false
	},
	"criteria": {
        {item_criteria}
    }
}
"""

## ── 1.7  _root égal à 01 ────────────────────────────────────────────────────
# Chaque item
r"""
"{item_id_prefix}{item_id}{item_id_suffix}": {
	"trigger": "minecraft:location",
	"conditions": {
		"player": {
			"type": "minecraft:entity_properties",
			"entity": "this",
			"predicate": {
				"type_specific/player": {
					"advancements": {
						"aia:collection/{collection_id}/{item_id_prefix}{item_id}{item_id_suffix}": true
					}
				}
			}
		}
	}
}
"""

# Fichier _root_01
# Fichier : aia:advancement/collection/_root_01_aia
r"""
{
	"display": {
		"icon": {
			"id": "minecraft:{icon_id}"
		},
		"title": {
			"text": "{collection_name}",
			"color": "#FFE73F",
			"bold": true
		},
		"description": {
			"text": "",
			"color": "green"
		},
		"background": "{background}",
		"frame": "challenge",
		"show_toast": false,
		"announce_to_chat": false,
		"hidden": false
	},
	"criteria": {
        {item_criteria}
    }
}
"""


################################################################################
###  2. FONCTION D'ITEM
###      aia:function/advancement/item/{item_id_prefix}{item_id}{item_id_suffix}
################################################################################


## ── 2.1  Item ───────────────────────────────────────────────────────────────
# Fichier : aia:function/advancement/item/{item_id_prefix}{item_id}{item_id_suffix}
r"""
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"{description}", item_name:"{item_name}", item_id:"{item_id_prefix}{item_id}{item_id_suffix}", collection_name:"{collection_name}", collection_id:"{collection_id}"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/{collection_id}/{item_id_prefix}{item_id}{item_id_suffix}
"""


################################################################################
###  3. FONCTION DE COLLECTION
###      aia:function/advancement/collection/{collection_id}
################################################################################


## ── 3.1  Collection ({collection_id} = colored_blocks pour la collection répartie en onglets) ──
# Fichier : aia:function/advancement/collection/{collection_id}
r"""
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {item_name:"{collection_name}", item_id:"{collection_id}", description:"", collection_name:"{collection_name}", collection_id:"{collection_id}"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:collection with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/aia/{number}_{collection_group}
"""


################################################################################
###  4. RECONNEXION - collection
###      aia:function/advancement/login/collection/{collection_id}
###      NOTE : colored_blocks_1 et colored_blocks_2 ont chacun leur fichier, plus colored_blocks_root.mcfunction pour la collection colored_blocks
################################################################################


## ── 4.1  Chaque collection - haut de page ───────────────────────────────────
# Fichier : aia:function/advancement/login/collection/{collection_id}
r"""
#> aia:advancement/login/collection/{collection_id}
#
# @within			aia:advancement/login/adv_check
#
#
# @description		Liste des items à actualiser
#
"""
# Dans une collection répartie en onglets, @within vaut aia:advancement/login/collection/{item_id}_root ({item_id} = colored_blocks)

## ── 4.2  Chaque item ────────────────────────────────────────────────────────
r"""
execute if entity @p[tag=aia.temp,advancements={aia:collection/{collection_id}/{item_id_prefix}{item_id}{item_id_suffix}=false}] if score @s aia.data.item.{item_id_prefix}{item_id}{item_id_suffix} matches 1 run advancement grant @p[tag=aia.temp] only aia:collection/{collection_id}/{item_id_prefix}{item_id}{item_id_suffix}
"""

## ── 4.3  Chaque collection - fin de page ────────────────────────────────────
r"""
scoreboard players operation @p[tag=aia.temp] aia.data.collection.{collection_id}.count = @s aia.data.collection.{collection_id}.count
"""

## ── 4.4  Collection répartie en onglets (colored_blocks_root.mcfunction, {item_id} = colored_blocks) ──
# Fichier : aia:function/advancement/login/collection/{item_id}_root
r"""
#> aia:advancement/login/collection/{item_id}_root
#
# @within			aia:advancement/login/adv_check
#
#
# @description		Liste des items à actualiser
#
"""
# Chaque onglet
r"""
execute unless score @s aia.data.collection.{collection_id}.count = @p[tag=aia.temp] aia.data.collection.{collection_id}.count run function aia:advancement/login/collection/{collection_id}
"""
# Fin de page
r"""
scoreboard players operation @p[tag=aia.temp] aia.data.collection.{item_id}.count = @s aia.data.collection.{item_id}.count
"""


################################################################################
###  5. RECONNEXION - adv_check
###      aia:function/advancement/login/adv_check
###      NOTE : les collections sont dans l'ordre des _root ; main.mcfunction (le même dossier) n'est pas généré et ne doit pas être supprimé
################################################################################


## ── 5.1  Collection - adv_check.mcfunction ──────────────────────────────────
# Haut de page
r"""
#> aia:advancement/login/adv_check
#
# @within			aia:advancement/login/main
#
#
# @description		Liste des collections à actualiser
#
"""
# Collections ({collection_id} = colored_blocks, qui appelle colored_blocks_root, pour la collection répartie en onglets)
# Fichier : aia:function/advancement/login/adv_check
r"""
execute unless score @s aia.data.collection.{collection_id}.count = @p[tag=aia.temp] aia.data.collection.{collection_id}.count run function aia:advancement/login/collection/{collection_id}
"""
# Fin de page
r"""
scoreboard players operation @p[tag=aia.temp] aia.score.inv = @s aia.score.inv
"""


################################################################################
###  6. RECONNEXION - adv_bypass_check
###      aia:function/advancement/login/adv_bypass_check
################################################################################


## ── 6.1  Collection - adv_bypass_check.mcfunction ───────────────────────────
# Haut de page
r"""
#> aia:advancement/login/adv_bypass_check
#
# @within			aia:admin/restore_player_advancement
#
#
# @description		Liste des collections à actualiser
#
"""
# Collections (chaque onglet séparément : colored_blocks_1 puis colored_blocks_2)
# Fichier : aia:function/advancement/login/adv_bypass_check
r"""
function aia:advancement/login/collection/{collection_id}
"""


################################################################################
###  7. SCOREBOARD - add
###      aia:function/advancement/scoreboard/add
###      NOTE : séparer chaque partie de la précédente par une ligne vide
################################################################################

## ── 7.1  Haut de page ───────────────────────────────────────────────────────
r"""
#> aia:advancement/scoreboard/add
#
# @within			
#
#
# @description		Création des objectifs par item et collection
#
"""

## ── 7.2  Item, 1ère partie de page  ─────────────────────────────────────────
# Fichier : aia:function/advancement/scoreboard/add
r"""
scoreboard objectives add aia.data.item.{item_id_prefix}{item_id}{item_id_suffix} dummy
"""

## ── 7.2  Collection, 2e partie de page : les collections, y compris colored_blocks, colored_blocks_1 et colored_blocks_2 ──
r"""
scoreboard objectives add aia.data.collection.{collection_id}.count dummy
"""

## ── 7.3  Collection, 3e partie de page : les collections finies, une par collection (chaque onglet, pas colored_blocks) ──
r"""
scoreboard objectives add aia.data.collection.{collection_id}.finished dummy
"""

## ── 7.4  Collection, 3e partie de page  ─────────────────────────────────────
# En-tête - Total item est la somme des {collection_count} de toutes les collections
r"""

# Texte - Nombre d'items en jeu et nombre d'items par collection
scoreboard players set #max_item_count aia.data.temp {total_item_count}"""

# Paragraphe, les lignes ne sont pas séparés entre chaque collection
r"""
scoreboard players set #max aia.data.collection.{collection_id}.count {collection_count}
"""

## ── 7.5  Item, 4e partie de page  ───────────────────────────────────────────
# En-tête
"""

# Texte - Couleur d'item dans le chat
"""

# Paragraphe, ordre alphabétique
r"""
scoreboard players set #{item_id_prefix}{item_id}{item_id_suffix} aia.item.color {display_color}
"""

## ── 7.6  Collection, 5e partie de page : une ligne par onglet (colored_blocks_1 et colored_blocks_2) ──
r"""
scoreboard players set #multi_tab aia.data.collection.{collection_id}.count 1
"""

################################################################################
###  8. SCOREBOARD - add
###      aia:function/advancement/scoreboard/add
###      NOTE : séparer chaque partie de la précédente par une ligne vide
################################################################################

## ── 8.1  Haut de page ───────────────────────────────────────────────────────
r"""
#> aia:advancement/reset
#
# @within			aia:admin/reset_game
#
#
# @description		
#

## This commands will cause a lag spike for the player, so this function is disabled for the moment
return fail
"""
## ── 8.2  Collection : retrait des advancements des collections ──
r"""
advancement revoke @s from aia:collection/{root_id}_{collection_id}
"""

################################################################################
###  9. VERSION DU JEU
###      pack.mcmeta et aia:function/text/load.mcfunction
###      NOTE : ces 2 fichiers ne sont pas générés, ils existent déjà : le générateur n'y modifie que la version du jeu, et seulement si elle est différente
################################################################################

## ── 9.1  Version du jeu ──────────────────────────────────────────────────────
r"""
{"text":"MC {game_version}","color":"#3FE7FF"}
"""
