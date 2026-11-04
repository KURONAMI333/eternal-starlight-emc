Gives Eternal Starlight's starlight crystals, deepsilver and unrealium metals, void and nightfall stones, crystal plants and loot-only trinkets ProjectE EMC, so an Eternal Starlight world can be fed into the Transmutation Table.

Eternal Starlight's materials come out of the ground, off its plants, and out of loot chests rather than out of recipes, and ProjectE can only price what a recipe leads to. Without this mod, starlight shards, unrealium ingots, crinoa vines and most of its stone read as 0.

## The wood is already handled

Eternal Starlight adds its logs to vanilla's log tags, and ProjectE already prices `#minecraft:logs` at 32 and `#minecraft:planks` at 8. Logs, planks, saplings, leaves and the polished blocks all get a value without this mod, so they are not repeated here.

## How the values are set

**Starlight crystals.** The shards are 256, like a prismarine shard, and the blocks are 2304 (9 shards). The clusters are unvalued: mining one drops 4 shards, so a cluster value would print. That is the same reason ProjectE leaves vanilla amethyst buds unvalued.

**Metals.** The ingot side carries the tier. Deepsilver's raws and ores are ProjectE-blacklisted, so `saltpeter_powder` is set at 21 so that every alloy and smelting path lands exactly on the derived ingot and never prints. The unrealium block is 2268 = 9 x 252, matching the derived ingot value.

**Compostable plants.** Anything that composts into bone meal is priced so it cannot undercut vanilla's cheapest bone meal route: chance 0.3 plants are 1, chance 0.5 are 2, chance 0.65 plants are 16, and the mushroom blocks are 64.

## What is left out

- Crystal clusters, for the shard reason above.
- `oxidized_golem_steel_ingot`, which only smelts into `golem_steel_ingot`, so valuing it would double-count the alloy route.
- The `?`-class loot (flare bricks, smithing templates, `loot_bag`, `flesh_grinder`, `eye_of_doom`, the four evidence-free music discs) whose reproduction path is only in Java code, so there is no recipe to anchor them to.

## Compatibility

Requires [ProjectE](https://www.curseforge.com/minecraft/mc-mods/projecte) 1.1.0+ and [Eternal Starlight](https://www.curseforge.com/minecraft/mc-mods/eternal-starlight) 0.9.1+ on NeoForge 1.21.1. This is an unofficial add-on that ships only EMC data and is not affiliated with either project.
