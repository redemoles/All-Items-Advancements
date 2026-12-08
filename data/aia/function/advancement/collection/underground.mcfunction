
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {item_name:"Underground", item_id:"underground", description:"", collection_name:"Underground", collection_id:"underground"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:collection with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/aia/10_underground
