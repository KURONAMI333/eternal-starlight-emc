Gives Eternal Starlight's starlight crystals, deepsilver and unrealium metals, void and nightfall stones, crystal plants and loot-only trinkets ProjectE EMC, so an Eternal Starlight world can be fed into the Transmutation Table.

Eternal Starlight's materials come out of the ground, off its plants, and out of loot chests rather than out of recipes, and ProjectE can only price what a recipe leads to. Without this mod, starlight shards, unrealium ingots, crinoa vines and most of its stone read as 0.

## The wood is already handled

Eternal Starlight adds its logs to vanilla's log tags, and ProjectE already prices `#minecraft:logs` at 32 and `#minecraft:planks` at 8. Logs, planks, saplings, leaves and the polished blocks all get a value without this mod, so they are not repeated here.

## How the values are set

**Starlight crystals.** The shards are 256, like a prismarine shard, and the blocks are 2304 (9 shards). The clusters are unvalued: mining one drops 4 shards, so a cluster value would print. That is the same reason ProjectE leaves vanilla amethyst buds unvalued.

**Metals.** The ingot side carries the tier. Deepsilver's raws and ores are ProjectE-blacklisted, so `saltpeter_powder` is set at 21 so that every alloy and smelting path lands exactly on the derived ingot and never prints. The unrealium block is 2268 = 9 x 252, matching the derived ingot value. The smithing upgrade templates are set at their 1-to-2 duplication equilibrium (four ingots plus stone), so they are valued without printing.

**Compostable plants.** Anything that composts into bone meal is priced so it cannot undercut vanilla's cheapest bone meal route: chance 0.3 plants are 1, chance 0.5 are 2, chance 0.65 plants are 16, and the mushroom blocks are 64.

## What is left out

- Crystal clusters, for the shard reason above.
- The `?`-class loot (flare bricks, `loot_bag`, `flesh_grinder`, `eye_of_doom`, the four evidence-free music discs) whose reproduction path is only in Java code, so there is no recipe to anchor them to.

## Compatibility

Requires [ProjectE](https://www.curseforge.com/minecraft/mc-mods/projecte) 1.1.0+ and [Eternal Starlight](https://www.curseforge.com/minecraft/mc-mods/eternal-starlight) 0.9.1+ on NeoForge 1.21.1. This is an unofficial add-on that ships only EMC data and is not affiliated with either project.

<p><a href="https://www.patreon.com/KURONAMI333"><img src="https://media.forgecdn.net/attachments/description/1564253/description_0b5d69f3-bf0d-4a38-8894-6883abaa65e9.png" width="250" height="100" alt="Support my mods on Patreon"></a> <a href="https://x.com/kuronami333"><img src="https://media.forgecdn.net/attachments/description/1564253/description_0ed421f9-f6e1-4334-8e1e-fac25c804fe6.png" width="250" height="100" alt="Follow @kuronami333 on X"></a> <a href="https://www.youtube.com/channel/UCoimycJCVZmxNKyX9Vr7Apg"><img src="https://media.forgecdn.net/attachments/description/1564253/description_b953be14-e0c1-4290-b5d3-5ae75107ce90.png" width="250" height="100" alt="Watch KURONAMI on YouTube"></a></p>

<p><img src="https://media.forgecdn.net/attachments/description/1537959/description_582d8b5a-1840-40ee-b403-c361b7f74006.png" alt="Need a custom mod?" width="776" height="95"></p>

<p align="center" style="text-align: center;">Paid commissions for videos, streams and servers. Send me your idea: <a href="mailto:kuronami.mods@gmail.com">kuronami.mods@gmail.com</a></p>

<p><img src="https://media.forgecdn.net/attachments/description/1537959/description_a7712950-22d2-40cb-94f6-b8edc51870b9.png" alt="" width="776" height="56"></p>

All Rights Reserved. Free to include in any modpack, on any platform, monetised or not; no permission or credit needed. Redistributing this mod on its own or a modified copy needs written permission.
Eternal Starlight is made by LeoLezury and contributors; ProjectE is made by sinkillerj and contributors.
Bugs and questions: comment on the CurseForge page, or DM [@kuronami333 on X](https://x.com/kuronami333).
Source code: https://github.com/KURONAMI333/eternal-starlight-emc
