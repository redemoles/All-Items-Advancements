
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"Thick", item_name:"Thick Potion", item_id:"potion_empty_thick", collection_name:"Potion", collection_id:"potion"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/potion/potion_empty_thick
