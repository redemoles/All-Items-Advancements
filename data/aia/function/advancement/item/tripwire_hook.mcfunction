
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"", item_name:"Tripwire Hook", item_id:"tripwire_hook", collection_name:"Functional and Redstone", collection_id:"redstone"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/redstone/tripwire_hook
