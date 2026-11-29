
execute if score #event_progress aia.data.temp matches 1 run data modify storage aia:temp item set value {description:"", item_name:"Wayfinder Armor Trim Smithing Template", item_id:"wayfinder_armor_trim_smithing_template", collection_name:"Miscellaneous", collection_id:"miscellaneous"}
execute if score #event_progress aia.data.temp matches 1 run function #aia:advancement with storage aia:temp item
execute unless score #event_progress aia.data.temp matches 1 run advancement revoke @s only aia:collection/miscellaneous/wayfinder_armor_trim_smithing_template
