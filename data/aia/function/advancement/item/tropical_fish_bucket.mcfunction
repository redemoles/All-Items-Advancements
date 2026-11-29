
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"", item_name:"Tropical Fish Bucket", item_id:"tropical_fish_bucket", collection_name:"Miscellaneous", collection_id:"miscellaneous"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/miscellaneous/tropical_fish_bucket
