
#> aia:advancement/login/adv_check
#
# @within			aia:advancement/login/main
#
#
# @description		Liste des collections à actualiser
#

execute unless score @s aia.data.collection.woods.count = @p[tag=aia.temp] aia.data.collection.woods.count run function aia:advancement/login/collection/woods
execute unless score @s aia.data.collection.tools.count = @p[tag=aia.temp] aia.data.collection.tools.count run function aia:advancement/login/collection/tools
execute unless score @s aia.data.collection.foods.count = @p[tag=aia.temp] aia.data.collection.foods.count run function aia:advancement/login/collection/foods
execute unless score @s aia.data.collection.redstone.count = @p[tag=aia.temp] aia.data.collection.redstone.count run function aia:advancement/login/collection/redstone
execute unless score @s aia.data.collection.decoration.count = @p[tag=aia.temp] aia.data.collection.decoration.count run function aia:advancement/login/collection/decoration
execute unless score @s aia.data.collection.colored_blocks.count = @p[tag=aia.temp] aia.data.collection.colored_blocks.count run function aia:advancement/login/collection/colored_blocks_root
execute unless score @s aia.data.collection.ocean.count = @p[tag=aia.temp] aia.data.collection.ocean.count run function aia:advancement/login/collection/ocean
execute unless score @s aia.data.collection.building.count = @p[tag=aia.temp] aia.data.collection.building.count run function aia:advancement/login/collection/building
execute unless score @s aia.data.collection.underground.count = @p[tag=aia.temp] aia.data.collection.underground.count run function aia:advancement/login/collection/underground
execute unless score @s aia.data.collection.dimension.count = @p[tag=aia.temp] aia.data.collection.dimension.count run function aia:advancement/login/collection/dimension
execute unless score @s aia.data.collection.enchantments.count = @p[tag=aia.temp] aia.data.collection.enchantments.count run function aia:advancement/login/collection/enchantments
execute unless score @s aia.data.collection.potion.count = @p[tag=aia.temp] aia.data.collection.potion.count run function aia:advancement/login/collection/potion
execute unless score @s aia.data.collection.miscellaneous.count = @p[tag=aia.temp] aia.data.collection.miscellaneous.count run function aia:advancement/login/collection/miscellaneous
scoreboard players operation @p[tag=aia.temp] aia.score.inv = @s aia.score.inv
