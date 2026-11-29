
#> aia:advancement/new_adv/cancel
#
# @within			aia:advancement/new_adv/root
#
# 
# @description		Annule l'item obtenu
#

$execute unless score @n[type=minecraft:marker,tag=aia.marker,distance=0..,predicate=aia:id_team] aia.data.item.$(item_id) matches 1 run advancement revoke @s only aia:collection/$(collection_id)/$(item_id)
