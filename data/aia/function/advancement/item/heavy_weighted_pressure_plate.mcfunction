
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"", item_name:"Heavy Weighted Pressure Plate", item_id:"heavy_weighted_pressure_plate", collection_name:"Functional and Redstone", collection_id:"redstone"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/redstone/heavy_weighted_pressure_plate
