
#> aia:advancement/reconnection/collection/colored_blocks_root
#
# @within			aia:advancement/reconnection/advancement/
#
#
# @description		Liste des items à actualiser
#

execute unless score @s aia.data.collection.colored_blocks_1.count = @p[tag=aia.temp] aia.data.collection.colored_blocks_1.count run function aia:advancement/reconnection/collection/colored_blocks_1
execute unless score @s aia.data.collection.colored_blocks_2.count = @p[tag=aia.temp] aia.data.collection.colored_blocks_2.count run function aia:advancement/reconnection/collection/colored_blocks_2

scoreboard players operation @p[tag=aia.temp] aia.data.collection.colored_blocks.count = @s aia.data.collection.colored_blocks.count
