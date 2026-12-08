
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"", item_name:"Waxed Exposed Copper Golem Statue", item_id:"waxed_exposed_copper_golem_statue", collection_name:"Underground", collection_id:"underground"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/underground/waxed_exposed_copper_golem_statue
