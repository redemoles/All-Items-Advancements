
#> aia:team/added_in_game
#
# @within			aia:player/join_team
#
#
# @description		Intégration dans une équipe
#

scoreboard players operation #team aia.id.team = @s aia.id.team
execute if score #event_progress aia.data.temp matches 1.. in aia:lobby as @n[type=minecraft:marker,tag=aia.marker,distance=0..,predicate=aia:id_team] run scoreboard players set @s aia.player.check 1

function aia:player/reset_effect
