
#> aia:admin/restore_player_advancements
#
# @within			
#
#
# @description		Commande manuelle - Donne au joueur tous les advancements de son équipe
#

scoreboard players operation #team aia.id.team = @s aia.id.team
tag @s add aia.temp
execute in aia:lobby as @n[type=minecraft:marker,tag=aia.marker,distance=0..,predicate=aia:id_team] run function aia:advancement/login/adv_bypass_check
tag @s remove aia.temp
execute in aia:lobby if entity @n[type=minecraft:marker,tag=aia.marker,distance=0..,predicate=aia:id_team] run tag @s remove aia.restore_player_advancements
