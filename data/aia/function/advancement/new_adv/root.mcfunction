
#> aia:advancement/new_adv/root
#
# @within			function tag "aia:advancement.json"
#
# 
# @description		Exécuté lorsqu'un joueur réalise un item
#

execute if score #event_progress aia.data.temp matches 1.. run return run function aia:advancement/new_adv/main with storage aia:temp item
$advancement revoke @s only aia:collection/$(collection_id)/$(item_id)
