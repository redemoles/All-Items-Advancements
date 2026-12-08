
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"Bad Omen III (1:40:00)", item_name:"Ominous Bottle", item_id:"ominous_bottle_3", collection_name:"Potion", collection_id:"potion"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/potion/ominous_bottle_3
