
#> aia:admin/reset_game
#
# @within			
#
#
# @description		
#

return run tellraw @s "This command is disabled"

execute as @a run function aia:advancement/reset

scoreboard objectives remove aia.id.team
scoreboard objectives remove aia.data.temp
scoreboard objectives remove aia.player.check
scoreboard objectives remove aia.player.disconnect
scoreboard objectives remove aia.stats.player.score

execute in aia:lobby run kill @e[type=minecraft:marker,tag=aia.marker,distance=0..]

function aia:load
