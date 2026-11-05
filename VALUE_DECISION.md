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

1. **Single cell.** 267 ids are written on NeoForge 1.21.1 (265 roots + 2 pins added
   by rule 16). There is no Forge 1.20.1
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
   `starlit_diamond_block` 73728, `unrealium_block` 2268) and the SMELTED stone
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
   The seven dye plants (`amaramber_grass`, `amaramber_grass_bush`,
   `amethysia_grass`, `blazebank_grass`, `glintgrass`, `golden_grass`,
   `vividstalk`, `tall_gladespike`, `tall_golden_grass`, `crescentleaf`) and
   `gloomcandle_root` are above this table because rule 16 lifted them to the
   dye they make (16, or 12 for lime); being above it only makes the compost
   route worth more, so the invariant is preserved. `spiral_kelp` is 48 for the
   arrow recipe (rule 16) and is not in the dye set.
   These sit *above* the vanilla cheapest route, so they never undercut vanilla
   bone meal. The 152 `composter_leak` B-findings of `emc_lint` are all of the
   "undecided (no --neoforge reference jars passed)" kind, the same accepted
   property as the BoP evidence.
6. **Crystals and clusters.** `blue/red_starlight_crystal_shard` 256 (prismarine
   shard band), `thioquartz_shard` 32 (amethyst shard band), `malarite` 32
   (amethyst shard band), `starcore` 256 (prismarine shard band),
   `starlit_diamond` 8192 (rule 16: the host jukebox recipe forces >= 8192;
   the old diamond-band value 910 came from the 9 -> 9 block path),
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
   `oxidized_golem_steel_ingot` is **valued** at 252 (2026-11-05 fix, agent
   decision, not a user ruling): its only entries are boss loot
   and chest loot, which is a source, not a reason to leave it unvalued, and
   it smelts into `golem_steel_ingot` 1:1. Both halves are 252, so that smelt
   is the no-print equality case (cf. rule 10 `velvetumoss_ball` 32 = 32);
   the alloy route is non-vanilla and unread by ProjectE, so no path prints.
   Oxidized is also the root of the whole oxidized derivative family
   (bars / block / nugget / tiles / ...), which cannot derive from the golem
   half because no golem -> oxidized recipe exists. The earlier
   "double-count" reading (Goety rule 6 `jade_ore` -> `jade`) does not apply:
   there the ore is a blacklist-forced intermediate and only the gem side
   carries the tier; here oxidized is a distinct obtainable item that must
   carry its own tier, and writing both halves makes the 1:1 smelt equal,
   not profitable.

   Metal roots added (all iron band, all ESTIMATE-free Vanilla band, except
   the smithing templates below which are equilibria):

   | root | value | why (band / equilibrium) |
   |------|-------|------------------------|
   | `deepsilver_ingot` | 256 | rule 16: host bucket/cauldron/shears/shield recipes force >= 256; was iron band 9x28 |
   | `aethersent_ingot` | 252 | iron band 9x28; `raw_aethersent` pe_forced_zero |
   | `amaramber_ingot` | 450 | rule 16: host torch recipe (1 nugget -> 6 torches, torch 9) forces nugget >= 50; was 252 |
   | `thermal_springstone_ingot` | 252 | iron band 9x28; `thermal_springstone` pe_forced_zero |
   | `golem_steel_ingot` | 252 | iron band 9x28; 1:1 smelt from oxidized (also 252), alloy non-vanilla |
   | `oxidized_golem_steel_ingot` | 252 | iron band 9x28; boss/chest loot root of the oxidized family |
   | `nebulaite` | 63 | 252/4: `raw_aethersent` x2 + deepslate x2 -> 4 (crafting_shaped) |
   | `flowglaze_upgrade_smithing_template` | 5 | 4x`glacite_shard`(1) + `eternal_ice`(1) |
   | `pungency_fruit_upgrade_smithing_template` | 140 | 4x`malarite`(32) + `nightfall_mud_bricks`(12) |
   | `forge_armor_trim_smithing_template` | 1040 | 4x`deepsilver_ingot`(256) + `voidstone`(16) |
   | `keeper_armor_trim_smithing_template` | 1040 | 4x`deepsilver_ingot`(256) + `grimstone`(16) |
   | `twining_armor_trim_smithing_template` | 1816 | 4x`amaramber_ingot`(450) + `grimstone`(16) |
   | `blooming_armor_trim_smithing_template` | 1816 | 4x`amaramber_ingot`(450) + `grimstone`(16) |
   | `starfire_upgrade_smithing_template` | 3312 | 4x252 + `starcore_block`(2304) |

   252 is the 9-exact form of the iron band (iron nugget 28 x 9). PE's own
   defaults iron (`256` / nugget `28`) is the documented vanilla
   `EMC Exploit` truncation; hand-writing 252 avoids that warning by
   construction, which is what `emc_lint` A (`ratio_not_multiple`) requires
   before this server run. It sits within 1.6% of the iron band the sibling
   add-ons use (see the comparison table at the end of this file).
   Two ingots left this band on 2026-11-05 (rule 16): `deepsilver_ingot` 256
   (exactly the vanilla bucket/cauldron/shears/shield route) and
   `amaramber_ingot` 450 (torch route via the 50-EMC nugget). Their duplicate
   recipes still hold: 9 x nugget is 2304 (deepsilver) / 450 (amaramber, 9 x 50),
   so `emc_lint` A stays 0. The templates that duplicate from them follow the
   new ingot values (1040 / 1816).
14. **Smithing upgrade templates are valued at the duplication equilibrium.**
   Every template has a 1 -> 2 duplication recipe
   (`4*ingot(tag) + stone + template -> 2 templates`, crafting_shaped), so a
   smaller value prints and a larger one over-prices the upgrade. The
   equilibrium `V = 4*ingot + stone` is the only choice that both values
   the template and does not print. The templates used to be left unvalued
   (old rule 13, "estimated exclusion"); the duplication recipes carry a
   real price anchor (4 ingots + stone), so they are ESTIMATE-free.
   Valuing them also lets `smithing_transform` GEAR (flowglaze / starfire /
   pungency upgrades) derive.
15. **Still deliberately unvalued after the fix** (each documented with its
   own reason; see rule 13 and the actual counts in `_docs/VERIFY.md`):
   - `thermal_springstone_bricks` / `..._slab` / `..._stairs` / `..._wall`:
     both recipes (crafting + stonecutting) take `thermal_springstone`
     itself, which is pe_forced_zero. There is no ingot-side path for these
     blocks, so ProjectE has no derivation path. They stay obtainable in
     game but carry no value. (Same shape as the ORE_BLOCKs.)
   - `torreya_campfire`: recipe takes `c:raw_materials/amaramber` (blacklisted
     raw) + `torreya_logs` + `c:rods/wooden`. The blacklisted raw blocks PE
     derivation. No PE path.
   - `shadow_snail_pie`: shapeless takes `raw_amaramber` (blacklisted) +
     `crinoa` + `cooked_shadow_snail_meat`. Same blocked input.
   - `amaramber_candle` (raw + string), `amaramber_lantern` (candle + nuggets)
     and `lunaris_cactus_fruit_lantern` (carved fruit + candle): all chain from
     the blacklisted `c:raw_materials/amaramber` via the candle, so PE has no
     derivation path for the whole chain.
   - `raw_aethersent_block` / `raw_amaramber_block` / `raw_deepsilver_block`:
     9:1 storage of the blacklisted raws themselves (value 0 by ProjectE's
     own tags). Storage blocks of forced-zero items carry nothing.
   - zero-floor slabs (`twilight_sandstone_slab`,
     `cut_twilight_sandstone_slab`, `eternal_ice_brick_slab`,
     `haze_ice_brick_slab`): their derivation is 1/2, and ProjectE floors
     1/2 to 0 (documented in the `emc_lint` zero-floor findings). Not a
     missing root; the items derive below 1 EMC.
   - loot-only weapons with no recipe at all (13, e.g. `glistering_sword`,
     `gravity_pickaxe`, `bow_of_blood`): boss/chest/barter loot only.
     Goety rule 5 leaves loot-only stateful GEAR unwritten (it derives if
     craftable; here nothing is craftable, so there is no derivation path
     and no vanilla band to price them against without a pure ESTIMATE).
     They stay obtainable in game but carry no value.
8. **Mushrooms.** The host `c:mushrooms` tag (`data/c/tags/item/mushrooms.json`:
   glowing_mushroom, shining_mushroom, bouldershroom, marimold) puts the four
   ES mushrooms in the same group as the vanilla red/brown mushrooms, which
   ProjectE values at 32 each (`c:mushrooms => red/brown mushroom` line in the
   server log). They are hand-set to **32** to sit on that item band (2026-11-05,
   rule 16): at 16 the tag derives at 16 and `bouldershroom_stew`, the host's
   copy of `minecraft:mushroom_stew` (70), came out at 38. At 32 the stew
   derives at exactly 70. Stems are 32 (mushroom band).
   The shroom blocks are 64 (mushroom block band; compost 0.85).
9. **Food and mob drops.** Meats are 64 (porkchop), `nightfall_spider_eye` **260**
   (rule 16: the host `comparator_from_nightfall_spider_eye` recipe needs
   >= 211 so the vanilla comparator (463) does not drop; was 128),
   `rookfish_air_sac` 192 (goat_horn), `starfire` 48 (feather band),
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
    - The 37 `?`-class ids EXCEPT the ones now priced by rules 7/14
      (flare/cut_flare bricks and variants, doomeden odds
      and ends except the mined blocks valued above,
      `starlight_silver_coin`, `starfire_bird_egg`, `rotten_ham`, `loot_bag`,
      `flesh_grinder`, `living_arm`, `shattered_sword_blade`,
      `butterfly_wings_amulet`, `broken_doomeden_bone`, `eye_of_doom`,
      `chiseled_flare_pillar`, and the 4 `?` music discs
      `music_disc_brisk`/`ether_rain`/`sacred_desert`/`spirit` which have no
      loot evidence in the jar): no recipe/loot/GEAR evidence.
    - Smithing templates (`flowglaze_upgrade_smithing_template`,
      `forge_armor_trim_smithing_template`,
      `pungency_fruit_upgrade_smithing_template`, `starfire_upgrade_smithing_template`,
      `twining_armor_trim_smithing_template`): NOW VALUED (rule 14, duplication
      equilibrium). The old "estimated exclusion" is superseded.
    - `starlight_lily_pad`: `?`-class, no evidence (dropped in the first lint run
      after an A-finding proved the id does not exist in the host jar).

## Rule 16 — Owner-approved band exceed (2026-11-05)

**2026-11-05 本人承認: ホストの代替レシピでバニラの値を下げないため、バンドを超えて値上げ**

The host jar carries 86 recipes whose result is a **vanilla** item (beds from yeti
fur, jukebox from the starlit diamond, piston/observer/comparator/dispenser/
dropper/lever/repeater/blast furnace from cinder brick, bucket/cauldron/shears/
shield/tripwire hook from deepsilver, torch from amaramber nugget, arrows from
spiral kelp, dye from the grasses, daylight detector/comparator/tinted glass from
the nightfall spider eye, ...). ProjectE derives a vanilla item from the cheapest
recipe that makes it, so ES primitives sitting on the vanilla band lowered **104
vanilla values** in the first 1.21.1 A/B run (`minecraft:jukebox` 8256 -> 974,
`purple_dye` 16 -> 1, `arrow` 14 -> 2, `cauldron` 1792 -> 1764, ...). Raising the
ES input until the host recipe no longer undercuts the vanilla baseline is the
only fix that keeps both "no vanilla value drops" and "no new EMC printer"; the
owner approved exceeding the bands in this file for that purpose.

Method: for every host recipe with a vanilla result, the requirement is
`sum(other ingredient values) + n * v >= output count * vanilla value`, so
`v >= (output count * baseline - other ingredients) / n`. The table lists the
binding recipe (the one with the highest bound) for each hand-set value. Values
are rounded up to the bound or slightly above it; nothing is below its bound.

| item | old | new | binding host recipe | bound |
|------|-----|-----|---------------------|-------|
| `white_yeti_fur` | 16 | 56 | `white_bed.json` 3 fur + 3 planks (8) -> `minecraft:white_bed` 168; colored beds go through fur + dye (16) | 3v + 24 >= 168 -> v >= 48 |
| `starlit_diamond` | 910 | 8192 | `jukebox_from_starlit_diamond.json` 8 planks + 1 -> `minecraft:jukebox` 8256 | v >= 8256 - 64 = 8192 |
| `starlit_diamond_block` | 8190 | 73728 | 9:1 storage; not a vanilla target. At 8190 the block -> 9 diamonds recipe prints 73728 - 8190 | 9 x 8192 |
| `deepsilver_ingot` | 252 | 256 | `bucket_from_deepsilver_ingot.json` 3 -> `minecraft:bucket` 768 (also cauldron 7 -> 1792, shears 2 -> 512, shield, tripwire hook) | 768 / 3 = 256 |
| `deepsilver_nugget` | 28 (derived) | 29 (pin) | the 1 ingot -> 9 nugget recipe printed 9 x 28 = 252 against the 256 ingot | 9v >= 256 -> v >= 29 |
| `amaramber_ingot` | 252 | 450 | `torch_from_amaramber_nugget.json` 1 nugget + 1 stick (4) -> 6 `minecraft:torch` (9) | nugget >= 54 - 4 = 50 -> ingot 9 x 50 = 450 |
| `cinder_brick` | 74 (derived) | 524 (pin) | `piston_from_cinder_brick.json` 2 brick + 3 planks (24) + 1 iron (256) + 1 redstone (64) -> 4 `minecraft:piston` (348) | 2v + 344 >= 1392 -> v >= 524 |
| `nightfall_spider_eye` | 128 | 260 | `daylight_detector_from_nightfall_spider_eye.json` 3 glass (1) + 3 eye + 3 wooden slabs (4) -> `minecraft:daylight_detector` 783 (comparator route needs >= 211) | 3v + 15 >= 783 -> v >= 256 |
| `spiral_kelp` | 1 | 48 | `arrow_from_spiral_kelp.json` 1 + stick (4) + flint (4) -> 4 `minecraft:arrow` (14) | v >= 56 - 8 = 48 |
| `amaramber_grass`, `amaramber_grass_bush`, `amethysia_grass`, `blazebank_grass`, `glintgrass`, `golden_grass`, `vividstalk` | 1 | 16 | `shapeless/<color>_dye_from_<item>.json` 1 plant -> 1 dye (16) | 16 |
| `tall_gladespike`, `tall_golden_grass` | 2 | 16 | `shapeless/yellow_dye_from_tall_*.json` -> 1 dye (16) | 16 |
| `crescentleaf` | 8 | 16 | `shapeless/yellow_dye_from_crescentleaf.json` -> 1 dye (16) | 16 |
| `gloomcandle_root` | 4 | 12 | `shapeless/lime_dye_from_gloomcandle_root.json` -> 1 `minecraft:lime_dye` (12) | 12 |
| `bouldershroom`, `marimold`, `glowing_mushroom`, `shining_mushroom` | 16 | 32 | `#c:mushrooms` band (vanilla red/brown mushroom 32); `bouldershroom_stew` 38 -> 70 | 32 |

Vanilla baselines are from the no-addon dump
`_work/emc-four-20261105/dumps-sisters/eternalstarlight-baseline-1211.json`
(`white_bed` 168, `jukebox` 8256, `piston` 348, `bucket` 768, `cauldron` 1792,
`shears` 512, `torch` 9, `arrow` 14, `daylight_detector` 783, `comparator` 463,
`dye` 16 / `lime_dye` 12). Ingredient values are the runtime values from the
same dump (planks 8, iron 256, redstone 64, quartz 256, glass 1, stick 4,
flint 4, wooden slab 4, brick 74 at the time of measurement).

Consequences (derived, not hand-set): colored yeti furs 56 + 16 = 72 (beds 240),
`starlit_diamond` gear and blocks (e.g. chestplate 65536, block 73728),
`amaramber` gear (chestplate 3600, nugget 50), `deepsilver` gear (+4 per piece,
e.g. chestplate 2048), `bouldershroom_stew` 70, dye-derived candles/glass/concrete.

### cinder_brick 524 pins an EMC printer

The 524 pin is what the piston route needs, but the brick's own recipe is
`1 lava_bucket + 2 starcore + 4 gravel -> 8 cinder_brick` (cost 592 at the
measured values), so 8 bricks are now worth 4192: about 3600 EMC per craft. PE
logs it (`EMC Exploit: ingredients (...) cost 592 but output value is 524`) and
keeps the value, so this is a real printer. The alternatives both have a worse
cost: raising `starcore` to >= 2088 removes it but cascades into
`starcore_block`, `starfire_upgrade_smithing_template` and every starcore recipe
at 8x the band, and leaving the brick at 74 brings back the 104-vanilla drop.
This is recorded as a known trade-off, not a solved case; the owner can pick the
starcore route later if the printer matters more than the starcore band.

### The synthetic trim row (`minecraft:iron_chestplate` + trim)

The A/B compare shows exactly one removed row that is not an ES id:

```
baseline  minecraft:iron_chestplate {trim: redstone + eternal_starlight:blooming}  7821
addon     minecraft:iron_chestplate {trim: redstone + eternal_starlight:blooming}  1045  (bump2; 1029 in bump1)
```

It is not a vanilla item losing value; it is a **synthetic stack PE invents for
`smithing_trim` recipes** (`SmithingRecipeMapper.getIngredients` = base /
addition / template; `SmithingTrimRecipe.getResultItem` always returns one
`minecraft:iron_chestplate` carrying the recipe's trim). Tag ingredients become a
fake-group dummy valued at the cheapest member
(`BaseRecipeTypeMapper`: `addConversion(1, dummy, member)` per member). So the row
is `dummy(base) + dummy(addition) + dummy(template)`:

| term | baseline | addon (bump2) | why it moved |
|------|----------|---------------|--------------|
| base (`#minecraft:trimmable_armor`) | 256 | 4 | the host overrides the vanilla armor tags with ES armor only (`data/minecraft/tags/item/foot_armor.json` etc.); glacite_boots is 4 |
| addition (`#minecraft:trim_materials`) | 32 (amethyst_shard) | 1 (`glacite_shard`) | the host adds 17 ES items to the tag (`data/minecraft/tags/item/trim_materials.json`) |
| template (`#minecraft:trim_templates`) | 7533 (snout) | 1040 (keeper/forge) | the host adds its 4 trim templates to the tag |
| **sum** | **7821** | **1045** | |

The arithmetic is exact and was confirmed across two builds: bump1 used the
1024 templates and measured 1029 = 1024 + 1 + 4; bump2 raised them to
1040/1816 and measured 1045 = 1040 + 1 + 4 (only the template term changed).

Restoring 7821 is not possible without a worse break, so the row is accepted:

- The ES trim templates are pinned by their 1 -> 2 duplication
  (`7*amaramber_ingot + grimstone + template -> 2`); raising keeper/forge above
  1040 would create a duplication printer, which is worse than this row.
- Raising `glacite_boots`/`glacite_shard` to ~6780 would price the whole ES
  armor and shard family absurdly, and still end at the base/template terms.
- Unvaluing the 17 `trim_materials` members would remove ~14 core ES items from
  EMC and still leave base + template.

Real items are unaffected: `ArmorTrimProcessor.recalculateEMC` computes
`currentEMC(base) + material + template` at runtime, so an iron chestplate
trimmed with redstone + blooming is worth 2048 + 64 + 1816 = 3928, not 1045. The
stored 1045 is only returned by `DataComponentManager.getEmcValue` for the exact
(stored) component combination, i.e. the synthetic dummy. Direction is safe
(the dummy is under-valued, not over-valued), and the row is mod content:
`compare_sisters.py`'s `is_mod_content` classifies it as such because
`eternal_starlight:` appears in its `data`.

## Metal-band comparison (siblings)

| item | Hexerei | Goety | Theurgy | Eternal Starlight (new) |
|------|---------|-------|---------|-------------------------|
| iron anchor | 256 | 256 | 256 (gold 2048 via 8 iron->1 gold, copper 128) | 256 deepsilver (rule 16); aethersent / thermal / golem / oxidized stay 252 = 9 x 28 |
| hand metal tier | none (herbal host) | `jade` 512 ESTIMATE (gem band) | none (metals conversion lattice) | 6 ingots x 252, 1 x 256 and 1 x 450 (THIS FIX) |
| loot-only gear | `mushroom_witch_hat` unvalued (no recipe) | rule 5: stateful loot GEAR unwritten | n/a | 13 loot-only weapons unvalued (rule 15) |
| smelting unity | n/a | n/a | n/a | `oxidized` <> `golem` both 252, 1:1 = equality |

252 sits within 1.6% of the sibling iron band; the 9-exact form is required
by `emc_lint` A (`ratio_not_multiple`) because these ingots have 9:1 nugget
recipes, where PE's own iron (256 / 28) is the documented Exploit case.
`deepsilver_ingot` had to move to 256 to keep the host's bucket/cauldron/
shears/shield recipes from lowering the vanilla items (rule 16); 256 x 9 is
still exact for the nugget recipe.

## Checks run

- `python3 tools/generate_emc.py --check` → `ok: 267 NeoForge ids` (exit 0).
- `python3 tools/check_emc_safety.py` → `OK: no aggregate tag in the conversion
  ingredients` (exit 0); `--inject-tag forge:ingots` → `FAIL ... aggregate tag
  forge:ingots` (exit 1). The checker is the mechanical form of the
  `custom_emc`/conversion-ingredient rule: no tag whose members disagree may be
  used as a conversion ingredient (a new external tag would otherwise move the
  vanilla side silently).
- A/B measurement (`_work/emc-four-20261105`, PE 1.1.0 + host 0.9.1, dedicated
  server, `reload` then dump):
  - baseline (no add-on) 1641 rows; add-on (bump2) 2355 rows.
  - `compare_sisters.py --ns eternal_starlight:` → `removed 1, added 715`,
    `NON-ETERNAL_STARLIGHT differences: 0`. The 1 removed row is the synthetic
    trim stack documented above; it is mod content, not a vanilla item.
  - log: `Registered 2355 EMC values`, 0 `Failed to read conversions`.
- `emc_lint.py` (survey + generated values + host + ProjectE jars):
  - 1.21.1: **A = 0**; B = 208, of which 152 are composter `undecided` (no
    --neoforge reference jars passed; the vanilla cheapest route is the
    documented 21.00 from rule 5 and the values sit above it), 49 are
    split-recipe (stonecutting 1 -> 2 slabs, 1 -> 9 bale bunches; accepted, the
    same accepted class as the BoP brimstone split), 1 variant-pair
    (carved_lunaris_cactus_fruit / lunaris_cactus_fruit; the carved variant has
    no byproduct in the jar, the same accepted reasoning as the Hexerei waxed
    pair) and 4 zero-floor (slab fractions 1/2 -> 0, documented as intended).
- Server EXPL (headless dedicated server, `server-eternalstarlight-1211/`,
  `/tmp/et_bump2_run2.log`):
  - With the add-on: 6 `EMC Exploit` lines: 3 are vanilla pre-existing (iron
    nuggets 252/256, diorite+cobblestone->andesite 17/16, gold nuggets 2043/2048),
    the `c:mushrooms` line, the `velvetumoss_ball` 32=32 equality, and the
    cinder_brick 592 -> 524 consequence of rule 16 (logged, see the printer
    section). `deepsilver_nugget` now reads 256 -> 261 (no drop).
  - Parse errors: 0 (`Considering file eternalstarlight_emc:...` read cleanly).
- Actual values (pregenerated_emc.json, 2355 total / 865 ES ids): see
  `_docs/VERIFY.md` for the cross-table.
- `emc_survey.py --verify-values`: 267 host ids referenced, 0 missing.
- Build: `_tools/gw mod-127-eternal-starlight-emc build` exits 0.

## Known, not fixed here

- **cinder_brick 524 creates a ~7x EMC printer** (`1 lava_bucket + 2 starcore +
  4 gravel -> 8 bricks`, cost 592 vs 8 x 524 = 4192). Removing it means either
  raising `starcore` to >= 2088 (8x band, cascades) or letting the 104 vanilla
  values drop. Rule 16 keeps the pin and records the trade-off.
- **The synthetic trim stack is under-valued** (7821 -> 1045). It is a mod
  pattern on an invented stack, not a vanilla item; the real 1:1 trim sum is
  still computed at runtime (3928 for the same trim). Rule 16 explains why the
  7821 cannot be restored.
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
- Players get no EMC for crystal clusters, thermal springstone bricks /
  slabs / stairs / walls, `torreya_campfire`, `shadow_snail_pie`, the
  `amaramber_candle` chain, raw blocks, zero-floor slabs and panes, the 13
  loot-only weapons, `raw_aethersent`/`raw_amaramber`/`raw_deepsilver`/
  `thermal_springstone` and the `?` items; that is intentional (rules 6, 13
  and 15), and each of them is still obtainable in game.
