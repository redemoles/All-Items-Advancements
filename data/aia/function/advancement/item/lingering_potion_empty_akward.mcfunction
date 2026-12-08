
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"Awkward", item_name:"Akward Lingering Potion", item_id:"lingering_potion_empty_akward", collection_name:"Potion", collection_id:"potion"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/potion/lingering_potion_empty_akward
