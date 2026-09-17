
#> aia:advancement/new_adv/multi_tab_collection
#
# @within			aia:advancement/new_adv/score
#
#
# @description		Exécuté lorsqu'un joueur réalise un item
#

$execute if score #multi_tab aia.data.collection.$(collection_id).count matches 1 run scoreboard players add @s aia.data.collection.colored_blocks.count 1
$execute if score #multi_tab aia.data.collection.$(collection_id).count matches 1 run scoreboard players operation @a[predicate=aia:id_team] aia.data.collection.colored_blocks.count = @s aia.data.collection.colored_blocks.count
