
#> aia:player/color/aqua
#
# @within			aia:player/join_team
#
#
# @description		Intégration dans une équipe
#

scoreboard players set @s aia.id.team 04
team join aia.004 @s
scoreboard players set @s aia.aqua 0
scoreboard players enable @s aia.aqua
function aia:advancement/reset
execute if score #event_progress aia.data.temp matches 1.. run function aia:team/added_in_game
