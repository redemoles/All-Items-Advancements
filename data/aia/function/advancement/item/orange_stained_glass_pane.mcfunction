
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"", item_name:"Orange Stained Glass Pane", item_id:"orange_stained_glass_pane", collection_name:"Colored blocks", collection_id:"colored_blocks_1"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/colored_blocks_1/orange_stained_glass_pane
