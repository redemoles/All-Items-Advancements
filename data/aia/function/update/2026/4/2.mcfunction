
#> aia:update/2026/4/2
#
# @within			aia:update/version_list
#
#
# @description		All Items Advancements 26.4.2
#

scoreboard players set #last_update aia.data.update 26042

scoreboard objectives add aia.data.item.brittle_ice dummy
scoreboard objectives add aia.data.item.calcite_pillar dummy
scoreboard objectives add aia.data.item.calcite_slab dummy
scoreboard objectives add aia.data.item.calcite_stairs dummy
scoreboard objectives add aia.data.item.calcite_wall dummy
scoreboard objectives add aia.data.item.chiseled_packed_ice dummy
scoreboard objectives add aia.data.item.chiseled_soulshale dummy
scoreboard objectives add aia.data.item.ice_ball dummy
scoreboard objectives add aia.data.item.ice_crystal dummy
scoreboard objectives add aia.data.item.icicle dummy
scoreboard objectives add aia.data.item.music_disc_flurry dummy
scoreboard objectives add aia.data.item.packed_ice_brick_slab dummy
scoreboard objectives add aia.data.item.packed_ice_brick_stairs dummy
scoreboard objectives add aia.data.item.packed_ice_brick_wall dummy
scoreboard objectives add aia.data.item.packed_ice_bricks dummy
scoreboard objectives add aia.data.item.polished_calcite dummy
scoreboard objectives add aia.data.item.polished_calcite_brick_slab dummy
scoreboard objectives add aia.data.item.polished_calcite_brick_stairs dummy
scoreboard objectives add aia.data.item.polished_calcite_brick_wall dummy
scoreboard objectives add aia.data.item.polished_calcite_bricks dummy
scoreboard objectives add aia.data.item.polished_calcite_slab dummy
scoreboard objectives add aia.data.item.polished_calcite_stairs dummy
scoreboard objectives add aia.data.item.polished_calcite_wall dummy
scoreboard objectives add aia.data.item.snow_brick_slab dummy
scoreboard objectives add aia.data.item.snow_brick_stairs dummy
scoreboard objectives add aia.data.item.snow_brick_wall dummy
scoreboard objectives add aia.data.item.snow_bricks dummy

scoreboard objectives add aia.data.item.lingering_potion_freezing_akward dummy
scoreboard objectives add aia.data.item.lingering_potion_freezing_mundane dummy
scoreboard objectives add aia.data.item.potion_freezing_akward dummy
scoreboard objectives add aia.data.item.potion_freezing_mundane dummy
scoreboard objectives add aia.data.item.splash_potion_freezing_akward dummy
scoreboard objectives add aia.data.item.splash_potion_freezing_mundane dummy
scoreboard objectives add aia.data.item.tipped_arrow_freezing_akward dummy
scoreboard objectives add aia.data.item.tipped_arrow_freezing_mundane dummy

scoreboard objectives add aia.data.collection.dimensions.count dummy
scoreboard objectives add aia.data.collection.dimensions.finished dummy

scoreboard objectives add aia.item.color dummy

scoreboard players set #max_item_count aia.data.temp 1895
scoreboard players set #max aia.data.collection.decoration.count 70
scoreboard players set #max aia.data.collection.building.count 180
scoreboard players set #max aia.data.collection.caves.count 188
scoreboard players set #max aia.data.collection.dimensions.count 98
scoreboard players set #max aia.data.collection.potion.count 196
scoreboard players set #max aia.data.collection.miscellaneous.count 151

execute in aia:lobby as @e[type=minecraft:marker,tag=aia.marker,distance=0..,predicate=aia:id_team] run scoreboard players operation @s aia.data.collection.dimensions.finished = @s aia.data.collection.nether.finished
execute in aia:lobby as @e[type=minecraft:marker,tag=aia.marker,distance=0..,predicate=aia:id_team] run scoreboard players operation @s aia.data.collection.dimensions.count = @s aia.data.collection.nether.count
tag @a add aia.restore_player_advancements
