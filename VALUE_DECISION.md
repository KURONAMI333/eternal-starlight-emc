# Value decisions — EMC for Eternal Starlight 0.1.0

The value table and the reason for every number live in `tools/generate_emc.py` (`VALUES`).
This file records the rules behind the table, how it was checked, and the rulings that are
not visible from a single line of the table.

## Sources

- Ids and recipes: the release jar `eternalstarlight-0.9.1+1.21.1+neoforge.jar`
  (CF 1080592, 59325382 bytes), read as a jar. NeoForge 1.21.1 only; no Forge 1.20.1
  cell exists for this host (the survey was run on the 1.21.1 jar only).
- Vanilla anchors: the ProjectE jar `ProjectE-1.21.1-PE1.1.0.jar`
  (`data/projecte/pe_custom_conversions/defaults.json`, read as a zip) and the
  add-on-absent server dump (`_work/emc-four-20261105/server-eternalstarlight-1211/`).
  Values quoted below are the runtime values from those dumps, not the JSON files.
- Classification: `emc_survey.py` on the above jars (PRIM 308 / AUTO 474 /
  GEAR 121 / ORE_BLOCK 22 / VANILLA_DROP 4 / SKIP 145 / `?` 37;
  pe_already_valued 72, prim_forced_zero 3).

Anchors used (defaults.json `values.before`, tags and items): logs 32, planks 8,
leaves 1, saplings 32, small_flowers 16, tall_flowers 32, sand 1, dirt 1, ice 1,
snow 1, snowball 1, gravel 4, basalt/tuff 4, andesite/granite/diorite 16, calcite 32,
moss_block 12, moss_carpet 8, glass 1, glowstone_dust 384 (c:dusts/glowstone),
vine 8, kelp 1, seagrass 1, sugar_cane 32, mangrove_roots 4, sweet_berries 16,
glow_berries 16, lily_pad 16, mushroom 32 (per item), slime_ball 32, egg 32,
apple 128, porkchop 64, cod 64, spider_eye 128, goat_horn 192, feather 48,
honey_bottle 48, rabbit_hide 16, turtle_scute 96, string 12, gunpowder 192,
skeleton_skull 256, prismarine_shard 256, prismarine_crystals 512,
ender_pearl 1024, ghast_tear 4096, nautilus_shell 1024, magma_block 128,
coral 16 / coral_block 64 / dead coral 1/4, flint 4, netherite_scrap 12288,
diamond (c:gems/diamond) 8192, creeper_drop_music_discs 2048.

## Rules

1. **Single cell.** 251 ids are written on NeoForge 1.21.1. There is no Forge 1.20.1
   cell because the host has no 1.20.1 release (the survey and the host jar are
   1.21.1-only, per the BRIEF).
2. **Write only what the baseline leaves unvalued.** All 72 ids that `pe_already_valued`
   reports are left unwritten. They already carry a value through vanilla tags:
   logs/planks/leaves/saplings `#minecraft:logs` 32 / `#minecraft:planks` 8 /
   `#minecraft:leaves` 1 / `#minecraft:saplings` 32, small flowers
   `#minecraft:small_flowers` 16, tall flowers `#minecraft:tall_flowers` 32. The
   crystallized lunar logs (blue/red_crystallized_lunar_log, dead_lunar_log) are
   in the host's own addition to `#minecraft:logs` and are covered the same way.
   `twilight_sand` is in `#minecraft:sand` but ProjectE has no sand *tag* value
   (only the per-item `minecraft:sand` 1), so it is hand-set to 1.
3. **Mostly primitives are written.** The exceptions are the 9:1 storage blocks
   (`crinoa_bale` 72, `raw_deepsilver_block` — not written; see rule 6 —
   `saltpeter_block` 189, `malarite_block` 288, `starcore_block` 2304,
   `starlit_diamond_block` 8190, `unrealium_block` 2268) and the SMELTED stone
   (`grimstone`, `voidstone`, `radianite`) which have smelting/crafting recipes
   but whose input sides (`cobbled_*`) carry the value. `starcore_light`,
   `orbflora_light` and the `*_starcore_block` family pockets have no recipe and
   are primitives.
4. **A primitive is priced at the vanilla item it stands in for**, in the same band
   as its material: `grimstone`/`voidstone` 16 (andesite), `radianite` 4 (basalt),
   `abysslate` family 4 (basalt), `dusted_gravel` 4 (gravel), `nightfall_dirt` /
   `nightfall_podzol` 1 (dirt), `nightfall_grass_block` and the `fantasy/golden/
   tenacious_nightfall_grass_block` 1 (grass_block; spreads onto dirt like grass,
   so they cannot sit above dirt), `nightfall_mud` 4 (gravel band; mud is dirt-like
   but mined), `crystallized_sand`/`twilight_sand` 1 (sand), `eternal_ice` /
   `haze_ice` / `thin_eternal_ice` / `glacite` 1 (ice), `ashen_snow` 1,
   `ashen_snowball` 1, `abyssal_magma_block` family 128 (magma_block),
   `red/blue_crystal_moss_block` / `cave_moss_block` 12 (moss_block),
   `fantasy_grass_carpet` 8 (moss_carpet; no carpet recipe), `dusk_glass` 1,
   `dusk_emitter`/`dusk_light`/`reinforced_dusk_light`/`doomeden_light`/
   `starcore_light`/`orbflora_light` 64 (glowstone band),
   `doomeden_bricks` 4 (nether brick band), `doomed_torch`/
   `doomed_redstone_torch` 1, `doomeden_keyhole`/
   `redstone_doomeden_keyhole` 256 (skeleton skull band), `drying_rack` 64,
   `alloy_furnace`/`oxidized_alloy_furnace` 64 (furnace band),
   `golem_steel_jet`/`oxidized_golem_steel_jet` 256, `starfire_bird_nest` 16
   (sea pickle band).
5. **Composer invariant (compost).** `data/neoforge/data_maps/item/compostables.json`
   in the host jar gives every chance. Vanilla bone meal EMC is derived; the
   vanilla cheapest route is leaves/short_grass at 21 EMC (1 x 21) and
   `crimson_roots` via the 0.65 step reaches 10.23. With
   `items_per_bone_meal = 1 + 6/chance`:
   - chance 0.3 items are 1 (21 items per bone meal x 1 = 21, equal to vanilla)
   - chance 0.5 items are 2 (13 x 2 = 26)
   - chance 0.65 items are 16 (10.23 x 16 = 163.7, the sweet_berries band)
   - chance 0.85 items (the mushroom blocks) are 64 (8.06 x 64 = 516)
   These sit *above* the vanilla cheapest route, so they never undercut vanilla
   bone meal. The 152 `composter_leak` B-findings of `emc_lint` are all of the
   "undecided (no --neoforge reference jars passed)" kind, the same accepted
   property as the BoP evidence.
6. **Crystals and clusters.** `blue/red_starlight_crystal_shard` 256 (prismarine
   shard band), `thioquartz_shard` 32 (amethyst shard band), `malarite` 32
   (amethyst shard band), `starcore` 256 (prismarine shard band),
   `starlit_diamond` 910 (diamond band 8192/9: the block 9 -> 9 path binds),
   `raw_flowglaze` 256 (prismarine shard band), `blue/red_starlight_crystal_block`
   2304 (9 shards) and `blazing_starcore_block` 2304 (9 starcore) are priced.
   `blue/red_starlight_crystal_cluster`, `blooming_blue/red_starlight_crystal_cluster`
   and `thioquartz_cluster` are **unvalued**: loot table
   `data/eternal_starlight/loot_table/blocks/blue_starlight_crystal_cluster.json`
   shows silk touch -> the cluster itself, otherwise 4 (2 exploded)
   `blue_starlight_crystal_shard` (+ Fortune). Any cluster value prints against
   shards. ProjectE leaves vanilla amethyst buds/cluster unvalued; this follows it.
   `dusted_shard` 4 (flint band) is a gravel loot drop.
7. **Metals: ingot side carries the tier, raws derive.** `c:ores/deepsilver` members
   (the 6 ore blocks) are blacklist-forced to 0 by ProjectE, and so is
   `raw_deepsilver` (`c:raw_materials/deepsilver`, prim_forced_zero is not set for
   it but the survey marks it circular; the alloy recipes
   `deepsilver_from_ores` (1 ore + saltpeter -> 2 ingots) and
   `deepsilver_from_raw_materials` (2 raw + saltpeter -> 3 ingots) and the smelt
   path (1 raw -> 1 ingot) all lead to `deepsilver_ingot` (AUTO, derived)).
   Because the alloy recipe type `eternal_starlight:alloy` is non-vanilla and not
   read by ProjectE, the derivation is through smelting, and the value must be
   set so no path prints: hand value on the *swing* item that all paths share
   with a 1:1 ratio, i.e. `saltpeter_powder` 21 = 3 x 85 + 21 = 276 (the
   raw-materials path at 3 raws x 85 + powder per 3 ingots). `raw_deepsilver` is
   **not** hand-set (rule 1 in the BoP/Hexerei sense: a c:raw_material is the
   classic blacklist case; its value derives from the alloy/saltpeter side).
   `saltpeter_block` is 189 (9 x 21). `unrealium_block` is 2268 = 9 x 252, the
   derived ingot value (9 x 252 = 2268; the iron-nugget truncation the
   `EMC Exploit` warning for iron itself shows, 9 x 28 = 252). `golem_steel_jet` /
   `oxidized_golem_steel_jet` are mined jets at 256 (iron jet band).
   `oxidized_golem_steel_ingot` is **unvalued**: its only entries are boss loot
   and chest loot; it smelts into `golem_steel_ingot` 1:1, so valuing it would
   double-count the alloy route.
8. **Mushrooms.** The host `c:mushrooms` tag (`data/c/tags/item/mushrooms.json`:
   glowing_mushroom, shining_mushroom, bouldershroom, marimold) matches the
   `c:mushrooms` member warning in the server log (`c:mushrooms => red/brown
   mushroom cost 16`). ProjectE's own `red/brown_mushroom` items are 32 each,
   but the *tag* member derives at 16. Host mushrooms are hand-set to 16 to
   match the tag derivation, not the item value. Stems are 32 (mushroom band).
   The shroom blocks are 64 (mushroom block band; compost 0.85).
9. **Food and mob drops.** Meats are 64 (porkchop), `nightfall_spider_eye` 128
   (spider_eye), `rookfish_air_sac` 192 (goat_horn), `starfire` 48 (feather band),
   `gleech_egg` 32 (egg), `aurora_deer_steak`/`ratlin_meat`/`shadow_snail_meat` 64,
   `rookfish`/`luminofish`/`luminaris` 64 (cod). `shadow_snail_shell` 96
   (turtle_scute), `creteor_hide` 16 (rabbit_hide), `frozen_tube` 32 (slime_ball
   band), `seeker_tentacle` 16 (rabbit_hide), `tooth_of_hunger` 128 (spider_eye).
10. **Slime recipe.** `velvetumoss_ball` -> 2 `minecraft:slime_ball` is a real
    vanilla-output recipe (`data/eternal_starlight/recipe/shapeless/slime_ball.json`).
    `velvetumoss_ball` is 32 (slime_ball band), so 1 x 32 = 2 x 16 = 32 (slime_ball
    derives at 16 through the 9-nugget truncation; the Exploit warning cost 32 =
    output 32 is the no-print equality case).
11. **Loot-only trinkets.** `battleaxe_pendant`/`crescent_pendant`/
    `warhammer_pendant` 512 (prismarine_crystals band), `pearl_necklace` 1024
    (ender_pearl band), `fungus_amulet` 4096 (ghast_tear band),
    `wand_of_teleportation` 1024 (ender_pearl), `book` 16 (clay_ball band),
    `shivering_gel` 32 (slime_ball band), `tenacious_petal` 32 (sugar_cane band),
    `soul_dew` 48 (honey_bottle band), `tangled_skull` 256 (skeleton_skull band).
12. **Music discs** (PROTOCOL note: 20 PRIM chest/boss ids). PE1.1.0 values
    `#minecraft:creeper_drop_music_discs` at 2048. The host's discs are valued
    at 2048 on the same band.
13. **Deliberately not valued** (asserted in `check()`):
    - The 4 crystal clusters + `thioquartz_cluster` (rule 6).
    - `raw_aethersent`, `raw_amaramber`, `thermal_springstone` (forced to zero
      by ProjectE's own tags; prim_forced_zero).
    - The 37 `?`-class ids (flare/cut_flare bricks and variants, doomeden odds
      and ends except the mined blocks valued above, smithing templates,
      `starlight_silver_coin`, `starfire_bird_egg`, `rotten_ham`, `loot_bag`,
      `flesh_grinder`, `living_arm`, `shattered_sword_blade`,
      `butterfly_wings_amulet`, `broken_doomeden_bone`, `eye_of_doom`,
      `chiseled_flare_pillar`, `blooming_armor_trim_smithing_template`,
      `keeper_armor_trim_smithing_template`, and the 4 `?` music discs
      `music_disc_brisk`/`ether_rain`/`sacred_desert`/`spirit` which have no
      loot evidence in the jar): no recipe/loot/GEAR evidence.
    - Smithing templates (`flowglaze_upgrade_smithing_template`,
      `forge_armor_trim_smithing_template`,
      `pungency_fruit_upgrade_smithing_template`, `starfire_upgrade_smithing_template`,
      `twining_armor_trim_smithing_template`): chest/boss loot; PE derives the
      vanilla templates through their recipes, but these have an alloy/swift recipe
      that is circular and no price anchor. Left unvalued (recorded as estimated
      exclusion).
    - `starlight_lily_pad`: `?`-class, no evidence (dropped in the first lint run
      after an A-finding proved the id does not exist in the host jar).

## Checks run

- `python3 tools/generate_emc.py --check` → `ok: 251 NeoForge ids`.
- `emc_lint.py` (survey + generated values + host + ProjectE jars):
  - 1.21.1: **A = 0**; B = 206, of which 152 are composter `undecided` (no
    --neoforge reference jars passed; the vanilla cheapest route is the
    documented 21.00 from rule 5 and the values sit above it), 49 are
    split-recipe (stonecutting 1 -> 2 slabs, 1 -> 9 bale bunches; accepted, the
    same accepted class as the BoP brimstone split), 1 variant-pair
    (carved_lunaris_cactus_fruit / lunaris_cactus_fruit; the carved variant has
    no byproduct in the jar, the same accepted reasoning as the Hexerei waxed
    pair) and 4 zero-floor (slab fractions 1/2 -> 0, documented as intended).
- Server EXPL (headless dedicated server, `server-eternalstarlight-1211/`,
  `/tmp/es_server_run4.log` + `/tmp/es_server_base2.log`):
  - With the add-on: 6 `EMC Exploit` lines, of which 3 are vanilla
    pre-existing (iron nuggets, diorite+cobblestone->andesite, gold nuggets)
    and 3 are the `c:mushrooms` tag pair + velvetumoss_ball 32=32 equality
    (both documented in rules 8 and 10).
  - Without the add-on (add-on jar removed): 3 lines, all vanilla.
  - The nova warnings are 0-vs-baseline identical except the 3 documented
    new ones; no vanilla value is lowered (the baseline diff has no
    `Existing values changed` class; values are added only).
  - Parse errors: 0 (`Considering file eternalstarlight_emc:...` read cleanly).
- `emc_survey.py --verify-values`: 251 host ids referenced, 0 missing.
- Build: `_tools/gw mod-127-eternal-starlight-emc build` exits 0.

## Known, not fixed here

- The 152 composter findings are a property of any compostable below ~48/count
  (vanilla's own `crimson_roots` already reaches 10.23). This add-on's cheapest
  compost route is 21 (the same as vanilla leaves) at chance 0.3, so it adds no
  new best route. The 0.65/0.85 blocks are at the berries/mushroom bands.
- `carved_lunaris_cactus_fruit` and `lunaris_cactus_fruit` are both 16 because
  both are mined blocks; the jar has no place-then-scrape byproduct for them
  (no carved-pumpkin-style Java path found in the recipe/loot data).
- `raw_deepsilver` derives through smelting to `deepsilver_ingot`; because the
  alloy recipe type is not read by ProjectE, the alloy route never prints
  (its inputs derive above the output). If a future ProjectE reads alloy
  recipes, this rule must be re-checked.
- Players get no EMC for crystal clusters, smithing templates, the 37 `?` items,
  `oxidized_golem_steel_ingot` and `raw_aethersent`/`raw_amaramber`/
  `thermal_springstone`; that is intentional (rules 7 and 13), and each of them
  is still obtainable in game.
