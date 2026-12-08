
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"Normal", item_name:"Lingering Potion of Water Breathing", item_id:"lingering_potion_water_breathing_akward", collection_name:"Potion", collection_id:"potion"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/potion/lingering_potion_water_breathing_akward
