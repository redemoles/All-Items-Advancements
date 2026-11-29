
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"", item_name:"Scrape Pottery Sherd", item_id:"scrape_pottery_sherd", collection_name:"Miscellaneous", collection_id:"miscellaneous"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/miscellaneous/scrape_pottery_sherd
