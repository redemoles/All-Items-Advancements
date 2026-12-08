
#> aia:advancement/new_adv/main
#
# @within			function tag "aia:advancement.json"
#
# 
# @description		Exécuté lorsqu'un joueur réalise un item
#

## Sélection de l'équipe du joueur
scoreboard players operation #team aia.id.team = @s aia.id.team

## Annule l'avancement si la partie est en pause ou si le joueur n'a pas d'équipe
execute if score #pause aia.data.temp matches 1 in aia:lobby run return run function aia:advancement/new_adv/cancel with storage aia:temp item
execute unless score @s aia.id.team matches 1.. in aia:lobby run return run function aia:advancement/new_adv/cancel with storage aia:temp item
execute if entity @s[tag=aia.temp] run return fail

## Ajout de l'avancement
tag @s add aia.temp
scoreboard players set #first_time aia.score.inv 0
execute in aia:lobby as @n[type=minecraft:marker,tag=aia.marker,distance=0..,predicate=aia:id_team] run function aia:advancement/new_adv/score with storage aia:temp item
tag @s remove aia.temp
execute unless score #first_time aia.score.inv matches 1 run return fail

## Messages
data modify storage aia:temp item.minute set from storage aia:temp hotbar.minute
data modify storage aia:temp item.second set from storage aia:temp hotbar.second
data modify storage aia:temp item.tick set from storage aia:temp hotbar.tick
function aia:advancement/new_adv/text with storage aia:temp item
