
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"", item_name:"Light Gray Wool Stairs", item_id:"light_gray_wool_stairs", collection_name:"Colored blocks", collection_id:"colored_blocks_2"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/colored_blocks_2/light_gray_wool_stairs
