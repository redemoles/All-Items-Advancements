
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"", item_name:"Polished Blackstone Brick Stairs", item_id:"polished_blackstone_brick_stairs", collection_name:"Dimensions", collection_id:"dimension"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/dimension/polished_blackstone_brick_stairs
