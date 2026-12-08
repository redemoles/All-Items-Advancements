
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {item_name:"Functional and Redstone", item_id:"redstone", description:"", collection_name:"Functional and Redstone", collection_id:"redstone"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:collection with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/aia/05_redstone
