
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {item_name:"Potion of Oozing", item_id:"potion_oozing_akward", description:"Normal", collection_name:"Potion", collection_id:"potion"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/potion/potion_oozing_akward
