
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {item_name:"Dimensions", item_id:"dimension", description:"", collection_name:"Dimensions", collection_id:"dimension"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:collection with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/aia/11_dimension
