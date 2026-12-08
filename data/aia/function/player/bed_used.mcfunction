
#> aia:player/bed_used
#
# @within			advancements #aia:in_game/bed_used
#
#
# @description		Nouveau point de réapparition pour une équipe
#

advancement revoke @s only aia:misc/bed_used
execute if score #event_progress aia.data.temp matches 1.. run scoreboard players set @s aia.player.bed_hotbar 40
