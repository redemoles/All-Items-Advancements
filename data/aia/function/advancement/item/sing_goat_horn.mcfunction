
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {item_name:"Sing Goat Horn", item_id:"sing_goat_horn", description:"", collection_name:"Miscellaneouss", collection_id:"miscellaneous"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/miscellaneous/sing_goat_horn
