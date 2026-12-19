
#> aia:admin/reset_game
#
# @within			
#
#
# @description		
#

execute unless score @s aia.admin.reset_game matches 1 run return run function aia:player/trigger/reset_game/enable

execute as @a run function aia:advancement/reset

scoreboard objectives remove aia.id.team
scoreboard objectives remove aia.data.temp
scoreboard objectives remove aia.player.check
scoreboard objectives remove aia.player.disconnect
scoreboard objectives remove aia.stats.player.score
scoreboard objectives remove aia.stats.player.death
scoreboard objectives remove aia.stats.team.score
scoreboard objectives remove aia.admin.reset_game

execute in aia:lobby run kill @e[type=minecraft:marker,tag=aia.marker,distance=0..]

function aia:load
