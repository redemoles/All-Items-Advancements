
#> aia:update/version_list
#
# @within			aia:timer/tick
#
#
# @description		Liste des mises à jour
#

execute unless score #last_update aia.data.update matches 1.. run scoreboard players set #last_update aia.data.update 26000

execute if score #last_update aia.data.update matches 26000..26001 run function aia:update/2026/0/2
execute if score #last_update aia.data.update matches 26002..26010 run function aia:update/2026/1/1
execute if score #last_update aia.data.update matches 26011..26012 run function aia:update/2026/1/3
execute if score #last_update aia.data.update matches 26013 run function aia:update/2026/2/0
execute if score #last_update aia.data.update matches 26020 run function aia:update/2026/3/0
execute if score #last_update aia.data.update matches 26030 run function aia:update/2026/4/0
execute if score #last_update aia.data.update matches 26040 run function aia:update/2026/4/1
execute if score #last_update aia.data.update matches 26041 run function aia:update/2026/4/2
execute if score #last_update aia.data.update matches 26042 run function aia:update/2026/4/3

tellraw @a [{"text":"\n[","color":"#6F6F6F"},{"text":"All Items ","color":"#F9F9F9"},{"text":"Advancements ","color":"#3FB7FF"},{"text":"26.4.3","color":"#FFE73F"},{"text":"]"},{"text":" Datapack updated!","color":"#FFFFFF"}]
