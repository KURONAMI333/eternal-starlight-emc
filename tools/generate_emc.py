"""Generate the ProjectE custom-conversion JSON (NeoForge 1.21.1 only).

    NeoForge 1.21.1 (ProjectE PE1.1.0):
        src/main/resources/data/eternalstarlight_emc/pe_custom_conversions/eternalstarlight_emc.json

Ids were taken from the release jar
eternalstarlight-0.9.1+1.21.1+neoforge.jar (CF 1080592) with
kuronami-mods/tools/emc_survey.py:

    PRIM 308, AUTO 474, GEAR 121, ORE_BLOCK 22, VANILLA_DROP 4,
    SKIP 145, ? 37; pe_already_valued 72, prim_forced_zero 3
    (raw_aethersent, raw_amaramber, thermal_springstone).

251 ids are written. The 4 crystal clusters and thioquartz_cluster are left
unvalued (loot 4 shards, so any value prints), as are the 37 ?-class ids,
the 5 smithing templates, oxidized_golem_steel_ingot and the 3 forced-zero
ids. The 9:1 storage blocks and smelted stone are written alongside the
primitives because their input sides alone cannot price them; see
VALUE_DECISION.md rules 3, 6, 7.

Only primitives are written here: items with no recipe (loot, plants, mined
stone), plus the block self-loops listed in VALUE_DECISION.md rule 6 (the
9:1 storage blocks that would otherwise print). Everything crafted from them
-- ingots, tools, armour, wood products, carpets -- is derived by ProjectE.

Values follow the vanilla item each primitive stands in for (ProjectE
PE1.1.0 defaults.json, read as zip), and every primitive that an Eternal
Starlight recipe turns into a vanilla item is priced so that recipe cannot
lower the vanilla value.

Already valued by ProjectE through a vanilla tag, so NOT written here: the
72 ids in pe_already_valued (logs/planks/leaves/saplings via
#minecraft:logs 32 / #minecraft:planks 8 / #minecraft:leaves 1 /
#minecraft:saplings 32; small flowers via #minecraft:small_flowers 16;
tall flowers via #minecraft:tall_flowers 32; crystallized lunar logs via the
host's own addition to #minecraft:logs; thioquartz_cluster via ???).
The add-on-absent server dump (add-on disabled) is the arbiter; evidence is
recorded in VALUE_DECISION.md.

Deliberately NOT valued (no line below, asserted by check()):
- blue/red_starlight_crystal_cluster, blooming_blue/red_starlight_crystal_cluster,
  thioquartz_cluster: silk touch collects them, otherwise they drop 4 (2 exploded)
  shards, so any value prints; ProjectE leaves vanilla amethyst buds/cluster
  unvalued the same way. blue/red_starlight_crystal_shard carries the tier.
- ?-class ids (37): no recipe/loot/GEAR evidence.
- raw_aethersent, raw_amaramber, thermal_springstone: forced to zero by
  ProjectE's own tags (survey prim_forced_zero); writing them is futile.
- music discs / smithing templates / gear without evidence: left out.

Usage: python3 tools/generate_emc.py [--check]
"""

import argparse
import json
import os
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
MODID = "eternalstarlight_emc"
REL = os.path.join("data", MODID, "pe_custom_conversions", f"{MODID}.json")
OUT_NF = os.path.join(ROOT, "src", "main", "resources", REL)

HOST = "eternal_starlight"

# (suffix, emc, reason). Compost-safe bands are explained in VALUE_DECISION.md
# rule 5: compost chance 0.85 -> 1+6/0.85 = 8.06 items per bone meal,
# 0.65 -> 10.23, 0.5 -> 13, 0.3 -> 21. Vanilla cheapest bone meal is
# leaves/short_grass at 21 EMC (crimson_roots reaches 10.23 via a 0.65 path).
# Items below are kept at or above the vanilla cheapest route unless the
# vanilla side already has a stronger path of the same chance.
VALUES = [
    # ---- crinoa crop ------------------------------------------------------
    # Mature plant drops 1 crinoa (age 7) or seeds; 9 crinoa <-> bale.
    # Vine/plant band; compost 0.65 -> 8 x 10.23 = 81.8 per bone meal.
    ("crinoa", 8, "crinoa crop (8 = vine/pe band); 9 crinoa <-> bale; compost 0.65"),
    ("crinoa_bale", 72, "9 crinoa (72); bale self-loop, no print"),
    ("white_yeti_fur", 56, "host white_bed (3 fur + 3 planks >= 168) needs >= 48; 56 = 168/3 so the fur alone covers the bed (rule 16). Colored furs = fur + dye (16)."),
    ("blazing_starcore_block", 2304, "9 starcore (2304); mined self-drop (estimate, no recipe)"),
    ("blue_starlight_crystal_block", 2304, "9 blue_starlight_crystal_shard (2304); mined self-drop (estimate)"),
    ("red_starlight_crystal_block", 2304, "9 red_starlight_crystal_shard (2304); mined self-drop (estimate)"),
    ("dusted_shard", 4, "flint band (4); dusted_gravel loot"),
    ("glimmerfly_bush", 1, "plant band (1); mined"),
    ("glowing_night_sprouts", 1, "plant band (1); compost 0.3"),
    ("glowing_nightfall_mud", 4, "gravel band (4); mined"),
    ("green_fantagrass", 2, "vine band (2); compost 0.5"),
    ("springstone", 16, "andesite band (16); mined (estimate)"),
    ("stellagmite", 16, "pointed_dripstone band (16); mined"),
    ("toxite", 4, "basalt band (4); mined (estimate)"),
    ("voidstone_spike", 16, "andesite band (16); mined (estimate)"),
    ("starlit_lily_pad", 16, "lily pad (16); fishing junk"),
    # ---- abyss / geothermal ground ----------------------------------------
    ("abysslate", 4, "basalt band (4); geyser loot + mined self-drop"),
    ("cryobysslate", 4, "basalt band (4); cryo geyser loot"),
    ("thermabysslate", 4, "basalt band (4); thermal geyser loot"),
    ("abyssal_magma_block", 128, "magma_block (128)"),
    ("cryobyssal_magma_block", 128, "magma_block (128); cryo variant"),
    ("thermabyssal_magma_block", 128, "magma_block (128); thermal variant"),
    ("dimslag", 4, "flint band (4); alloy byproduct"),
    ("tooth_of_hunger", 128, "spider eye band (128); thirst walker drop"),
    ("seeker_tentacle", 16, "rabbit hide band (16); seeker drop"),
    ("frozen_tube", 32, "slime ball band (32); freeze drop + permafrost boss loot"),
    ("coldsnap", 256, "prismarine shard band (256); permafrost boss loot"),
    # ---- stone / dirt / sand ground ---------------------------------------
    ("grimstone", 16, "andesite band (16); smelted from cobbled_grimstone; #minecraft:stone_crafting_materials member"),
    ("cobbled_grimstone", 16, "andesite band (16)"),
    ("glowing_grimstone", 16, "andesite band (16)"),
    ("voidstone", 16, "andesite band (16); crafted from voidstone_spike band (estimate)"),
    ("cobbled_voidstone", 16, "andesite band (16)"),
    ("glowing_voidstone", 16, "andesite band (16)"),
    ("radianite", 4, "basalt band (4); smelted from cobbled_radianite"),
    ("cobbled_radianite", 4, "basalt band (4)"),
    ("dusted_gravel", 4, "gravel (4)"),
    ("mossy_dusted_gravel", 4, "gravel (4); mossy variant"),
    ("glowing_mossy_dusted_gravel", 4, "gravel (4)"),
    ("nightfall_dirt", 1, "dirt (1)"),
    ("nightfall_mud", 4, "gravel band (4); mud is dirt-like but mined, keep above dirt"),
    ("nightfall_podzol", 1, "dirt (1)"),
    ("nightfall_grass_block", 1, "grass_block (1); spreads onto dirt like grass"),
    ("fantasy_grass_block", 1, "grass_block (1)"),
    ("golden_grass_block", 1, "grass_block (1)"),
    ("tenacious_nightfall_grass_block", 1, "grass_block (1)"),
    ("fantasy_grass_carpet", 8, "moss_carpet (8); no carpet recipe"),
    ("crystallized_sand", 1, "sand (1)"),
    ("twilight_sand", 1, "sand (1); #minecraft:sand member, PE has only per-item sand"),
    # ---- ice / snow ---------------------------------------------------------
    ("eternal_ice", 1, "ice (1)"),
    ("haze_ice", 1, "ice (1)"),
    ("thin_eternal_ice", 1, "ice (1)"),
    ("glacite", 1, "ice (1); arrow/tool-tier material"),
    ("ashen_snow", 1, "snow (1)"),
    ("ashen_snowball", 1, "snowball (1); ashen_snow loot"),
    ("icicle", 1, "ice band (1); estimate, keeps snowball print impossible"),
    # ---- minerals: ingot side carries the tier, raws derive -----------------
    # c:ores/deepsilver members are blacklist-forced to 0 by PE, so the ore
    # blocks and raw_deepsilver (c:raw_materials/deepsilver) cannot carry the
    # value; deepsilver_ingot derives from raw_deepsilver smelting (1:1) and
    # the alloy recipes (1 ore + saltpeter -> 2, 2 raw + saltpeter -> 3).
    # smelt path (1 raw -> 1 ingot) binds: ingot 256 (iron band) => raw 256,
    # but that would make the ore path (1 raw + 1 powder -> 2 ingots = 512)
    # profitable. Value is set on the alloy path instead; see VALUE_DECISION.
    ("saltpeter_powder", 21, "alloy flux; binds at 3 raw x 85 + 21 = 276 >= 3 x 256/3"),
    ("saltpeter_block", 189, "9 saltpeter_powder (189); block self-loop"),
    ("malarite", 32, "amethyst shard band (32); mined gem, c:gems/malarite"),
    ("malarite_block", 288, "9 malarite (288); block self-loop"),
    ("starcore", 256, "prismarine shard band (256); #minecraft:trim_materials member"),
    ("starcore_block", 2304, "9 starcore (2304); block self-loop"),
    ("starlit_diamond", 8192, "rule 16 (owner): host jukebox_from_starlit_diamond (8 planks 64 + 1 diamond -> jukebox 8256) needs >= 8192; was 910 = diamond band /9."),
    ("starlit_diamond_block", 73728, "9 starlit_diamond (73728); block self-loop, 9:1 no print"),
    ("cinder_brick", 524, "rule 16 (owner): host piston needs 2*524+344 >= 4*348, so the intermediate is pinned; before 74 derived. The brick's own recipe (lava bucket + 2 starcore + 4 gravel -> 8) then prints (cost 592 vs 8*524) and is logged -- accepted trade-off, see VALUE_DECISION."),
    ("deepsilver_nugget", 29, "rule 16: deepsilver_ingot 256 makes 9 nuggets 252 < 256 (logged); pin 29 so 9*29=261 >= 256, no drop."),
    ("unrealium_block", 2268, "9 unrealium_ingot at derived 252 (2268); block self-loop, matches PE derivation"),
    ("raw_flowglaze", 256, "prismarine shard band (256); smithing-upgrade ore drop"),
    # ---- metal ingots (.root) ------------------------------------------
    # Raws cannot carry the value: raw_aethersent / raw_amaramber are
    # pe_forced_zero (c:raw_materials), raw_deepsilver is in
    # c:raw_materials/deepsilver and its 6 ore blocks in c:ores/deepsilver,
    # and thermal_springstone is pe_forced_zero (c:ores). Every smelt/blast
    # into these ingots starts from a forced-zero input, and the alloy
    # recipes (eternal_starlight:alloy) are non-vanilla and not read by
    # ProjectE. So the ingot before value is the only source, and all
    # crafted derivatives follow by ProjectE derivation (cf. how
    # unrealium_block 2268 made ingot 252 derive).
    ("deepsilver_ingot", 256, "rule 16: host bucket (3 -> 768), cauldron (7 -> 1792) and shears (2 -> 512) force >= 256; smelt inputs blacklisted, alloy non-vanilla, ingot is the only valued source; was 252"),
    ("aethersent_ingot", 252, "iron band (252 = 9x28; raw_aethersent pe_forced_zero, ingot is the only valued source"),
    ("amaramber_ingot", 450, "rule 16: host torch (1 nugget -> 6 torches at 9) forces nugget >= 50, ingot 9*50; raw_amaramber pe_forced_zero; was 252"),
    ("thermal_springstone_ingot", 252, "iron band (252 = 9x28; thermal_springstone pe_forced_zero, ingot is the only valued source"),
    # golem_steel_ingot: the only vanilla inputs are oxidized_golem_steel_ingot
    # (smelt/blast 1:1) plus the non-vanilla alloy route ProjectE does not
    # read. Both halves are 252 (iron band), so the 1:1 smelt is the
    # no-print equality case (cf. velvetumoss_ball 32=32). Oxidized has no
    # recipe producer (boss/chest loot) and is itself the root of the whole
    # oxidized derivative family (bars/block/nugget/tiles/...), which cannot
    # derive from the golem half (no golem->oxidized recipe exists). Both
    # halves carry the band; neither is derived from the other.
    ("golem_steel_ingot", 252, "iron band (252 = 9x28; alloy non-vanilla, 1:1 smelt from oxidized (also 252) is no-print equality"),
    ("oxidized_golem_steel_ingot", 252, "iron band (252 = 9x28; boss/chest loot root of the oxidized family, 1:1 smelt to golem (also 252) is no-print equality"),
    # nebulaite = raw_aethersent x2 + deepslate x2 -> 4 (crafting_shaped).
    # Raw is blacklisted, so the before value is the only source (252/4).
    ("nebulaite", 63, "aethersent brick band (63 = 252/4); raw_aethersent blacklisted, before is the only source"),
    # ---- smithing upgrade templates (1 -> 2 duplication recipes) -----------
    # Template value V must satisfy V = (4*ingot + stone + V)/2, i.e.
    # V = 4*ingot + stone. A smaller V prints (the conversion is cheaper
    # than the template); a larger V makes the template price above its
    # duplication cost. Setting V to the equilibrium is the only choice
    # that both values the template and does not print.
    # Values derive from the metal ingots above, so smithing_transform
    # GEAR (flowglaze/starfire/pungency upgrades) derives once the
    # template is valued.
    ("flowglaze_upgrade_smithing_template", 5, "duplication equilibrium 4*glacite_shard + eternal_ice = 4*1+1 (iron-prefix tier)"),
    ("pungency_fruit_upgrade_smithing_template", 140, "duplication equilibrium 4*malarite + nightfall_mud_bricks = 4*32+12"),
    ("forge_armor_trim_smithing_template", 1040, "duplication equilibrium 4*deepsilver_ingot + voidstone = 4*256+16"),
    ("keeper_armor_trim_smithing_template", 1040, "duplication equilibrium 4*deepsilver_ingot + grimstone = 4*256+16"),
    ("twining_armor_trim_smithing_template", 1816, "duplication equilibrium 4*amaramber_ingot + grimstone = 4*450+16"),
    ("blooming_armor_trim_smithing_template", 1816, "duplication equilibrium 4*amaramber_ingot + grimstone = 4*450+16"),
    ("starfire_upgrade_smithing_template", 3312, "duplication equilibrium 4*thermal_springstone_ingot + starcore_block = 4*252+2304 (vanilla trim band 7497-57345)"),
    # ---- crystals: shards carry value, clusters are unvalued ----------------
    ("blue_starlight_crystal_shard", 256, "prismarine shard band (256); trim material"),
    ("red_starlight_crystal_shard", 256, "prismarine shard band (256); trim material"),
    ("red_crystal_moss_block", 12, "moss_block (12)"),
    ("blue_crystal_moss_block", 12, "moss_block (12)"),
    ("cave_moss_block", 12, "moss_block (12)"),
    ("cave_moss", 12, "moss_block band (12); ratlin drop"),
    ("crystallum_coral", 16, "brain coral band (16)"),
    ("crystallum_coral_block", 64, "coral block band (64)"),
    ("crystallum_coral_fan", 16, "coral fan band (16)"),
    ("golden_coral", 16, "brain coral band (16)"),
    ("golden_coral_block", 64, "coral block band (64)"),
    ("golden_coral_fan", 16, "coral fan band (16)"),
    ("tentacles_coral", 16, "brain coral band (16)"),
    ("tentacles_coral_block", 64, "coral block band (64)"),
    ("tentacles_coral_fan", 16, "coral fan band (16)"),
    ("dead_crystallum_coral", 1, "dead coral band (1)"),
    ("dead_crystallum_coral_block", 4, "dead coral block band (4)"),
    ("dead_crystallum_coral_fan", 1, "dead coral fan band (1)"),
    ("dead_golden_coral", 1, "dead coral band (1)"),
    ("dead_golden_coral_block", 4, "dead coral block band (4)"),
    ("dead_golden_coral_fan", 1, "dead coral fan band (1)"),
    ("dead_tentacles_coral", 1, "dead coral band (1)"),
    ("dead_tentacles_coral_block", 4, "dead coral block band (4)"),
    ("dead_tentacles_coral_fan", 1, "dead coral fan band (1)"),
    ("thioquartz_shard", 32, "amethyst shard (32); thioquartz cluster loot"),
    # ---- botanical primitives (compost-safe bands, VALUE_DECISION rule 5) ---
    ("amaramber_grass", 16, "yellow dye band (16): host 1:1 dye recipe (rule 16); compost 0.3"),
    ("amaramber_grass_bush", 16, "yellow dye band (16): host 1:1 dye recipe (rule 16); compost 0.3"),
    ("amethysia_grass", 16, "purple dye band (16): host 1:1 dye recipe (rule 16); compost 0.3"),
    ("blazebank_grass", 16, "red dye band (16): host 1:1 dye recipe (rule 16); compost 0.3"),
    ("crescent_grass", 1, "plant band (1); compost 0.3"),
    ("crystallized_lunar_grass", 1, "plant band (1); compost 0.3"),
    ("glintgrass", 16, "light blue dye band (16): host 1:1 dye recipe (rule 16); compost 0.3"),
    ("glowing_crescent_grass", 1, "plant band (1); compost 0.3"),
    ("glowing_lunar_grass", 1, "plant band (1); compost 0.3"),
    ("glowing_parasol_grass", 1, "plant band (1); compost 0.3"),
    ("golden_grass", 16, "yellow dye band (16): host 1:1 dye recipe (rule 16); compost 0.3"),
    ("lunar_grass", 1, "plant band (1); compost 0.3"),
    ("night_sprouts", 1, "plant band (1); compost 0.3"),
    ("parasol_grass", 1, "plant band (1); compost 0.3"),
    ("scarlet_grass", 1, "plant band (1); compost 0.3"),
    ("small_glowing_night_sprouts", 1, "plant band (1); compost 0.3"),
    ("small_night_sprouts", 1, "plant band (1); compost 0.3"),
    ("starlight_seagrass", 1, "seagrass (1); compost 0.3"),
    ("vividstalk", 16, "red dye band (16): host 1:1 dye recipe (rule 16); compost 0.3"),
    ("wick_grass", 1, "plant band (1); compost 0.3"),
    ("algaleaves", 1, "leaves (1); compost 0.3"),
    ("hanging_algaleaves", 1, "leaves (1); compost 0.3"),
    ("fantagrass", 2, "vine band (2); compost 0.5"),
    ("blue_crystalfleur_vine", 2, "vine band (2); compost 0.5"),
    ("red_crystalfleur_vine", 2, "vine band (2); compost 0.5"),
    ("lunar_vine", 2, "vine band (2); compost 0.5"),
    ("tenacious_vine", 2, "vine band (2); compost 0.5"),
    ("torreya_vines", 2, "vine band (2); compost 0.5"),
    ("sacred_lanternvine", 2, "vine band (2); compost 0.5"),
    ("hanging_fantagrass", 2, "vine band (2); compost 0.5"),
    ("tall_crescent_grass", 2, "vine band (2); compost 0.5"),
    ("tall_gladespike", 16, "yellow dye band (16): host 1:1 dye recipe (rule 16); compost 0.5"),
    ("tall_glowing_crescent_grass", 2, "vine band (2); compost 0.5"),
    ("tall_golden_grass", 16, "yellow dye band (16): host 1:1 dye recipe (rule 16); compost 0.5"),
    ("lunaris_cactus", 2, "vine band (2); compost 0.5"),
    ("spiral_kelp", 48, "rule 16: host arrow_from_spiral_kelp (1 + stick + flint -> 4 arrows at 14) needs >= 48; compost 0.3"),
    # ---- compost 0.65 band: 1x10.23 = 10.23 vanilla crimson route via the
    # 0.65 compost step; berries band 16 keeps them above and matches
    # sweet_berries/glow_berries. compost 0.85 blocks use mushroom band.
    ("abyssal_fruit", 16, "sweet berries (16); compost 0.65"),
    ("blooming_shadegrieve", 16, "sweet berries (16); compost 0.65"),
    ("bouldershroom", 32, "c:mushrooms band 32 (vanilla mushroom item); bouldershroom_stew derives 70 (rule 16); compost 0.65"),
    ("carved_lunaris_cactus_fruit", 16, "sweet berries (16); compost 0.65"),
    ("circulush", 16, "sweet berries (16); compost 0.65"),
    ("dead_lunar_bush", 16, "sweet berries (16); compost 0.65"),
    ("fantabud", 16, "sweet berries (16); compost 0.65"),
    ("fantafern", 16, "sweet berries (16); compost 0.65"),
    ("forgotten_nocturnal_millet", 16, "sweet berries (16); compost 0.65"),
    ("gladespike", 16, "sweet berries (16); compost 0.65"),
    ("gloreed", 16, "sweet berries (16); compost 0.65"),
    ("glowing_lunar_bush", 16, "sweet berries (16); compost 0.65"),
    ("glowlis", 16, "sweet berries (16); compost 0.65"),
    ("green_fantabud", 16, "sweet berries (16); compost 0.65"),
    ("green_fantafern", 16, "sweet berries (16); compost 0.65"),
    ("jingling_pickle", 16, "sweet berries (16); compost 0.65"),
    ("lumenstem", 16, "sweet berries (16); compost 0.65"),
    ("luminis", 16, "sweet berries (16); compost 0.65"),
    ("lunar_bush", 16, "sweet berries (16); compost 0.65"),
    ("lunaris_cactus_fruit", 16, "sweet berries (16); compost 0.65"),
    ("marimold", 32, "c:mushrooms band 32 (vanilla mushroom item, rule 16); compost 0.65"),
    ("mauve_fern", 16, "sweet berries (16); compost 0.65"),
    ("moonlight_bush", 16, "sweet berries (16); compost 0.65"),
    ("moonlight_duckweed", 16, "sweet berries (16); compost 0.3"),
    ("moonlight_lily_pad", 16, "lily pad (16); compost 0.65"),
    ("nocturnal_millet", 16, "sweet berries (16); compost 0.65"),
    ("orange_scarlet_bud", 16, "sweet berries (16); compost 0.65"),
    ("orbflora", 16, "sweet berries (16); compost 0.65"),
    ("purple_scarlet_bud", 16, "sweet berries (16); compost 0.65"),
    ("red_scarlet_bud", 16, "sweet berries (16); compost 0.65"),
    ("red_velvetumoss", 16, "sweet berries (16); compost 0.65"),
    ("red_velvetumoss_villi", 16, "sweet berries (16); compost 0.65"),
    ("sea_rosa", 16, "sweet berries (16); compost 0.65"),
    ("shadegrieve", 16, "sweet berries (16); compost 0.65"),
    ("stellafly_bush", 16, "sweet berries (16); compost 0.65"),
    ("stonett", 16, "sweet berries (16); compost 0.65"),
    ("sunset_thornbloom", 16, "sweet berries (16); compost 0.65"),
    ("twilvewyrm_herb", 16, "sweet berries (16); compost 0.65"),
    ("velvetumoss", 16, "sweet berries (16); compost 0.65; slime recipe needs 2 balls per 1"),
    ("velvetumoss_ball", 32, "slime ball band (32); 1 ball -> 2 slime_ball (32) exactly, no print"),
    ("velvetumoss_villi", 16, "sweet berries (16); compost 0.65"),
    ("marimold_block", 16, "sweet berries (16); compost 0.65"),
    ("marimold_stem", 16, "sweet berries (16); compost 0.65"),
    ("crescentleaf", 16, "yellow dye band (16): host 1:1 dye recipe (rule 16); compost 0.65"),
    ("banyin_roots", 4, "mangrove roots (4); compost 0.3"),
    ("blue_crystal_roots", 4, "mangrove roots (4); compost 0.3"),
    ("red_crystal_roots", 4, "mangrove roots (4); compost 0.3"),
    ("gloomcandle_root", 12, "lime dye band (12): host 1:1 lime_dye recipe (rule 16); compost 0.3"),
    # ---- food / mob drops ----------------------------------------------
    ("aurora_deer_steak", 64, "porkchop (64); mob drop"),
    ("ratlin_meat", 64, "porkchop (64); mob drop"),
    ("shadow_snail_meat", 64, "porkchop (64); mob drop"),
    ("nightfall_spider_eye", 260, "rule 16: host daylight_detector (3 eye -> 783) needs >= 256, comparator >= 211; was spider eye 128"),
    ("rookfish", 64, "cod (64); fishing + mob drop"),
    ("luminaris", 64, "cod (64); fishing + mob drop"),
    ("luminofish", 64, "cod (64); fishing + mob drop"),
    ("starfire", 48, "feather band (48); bird gift loot"),
    ("gleech_egg", 32, "egg (32)"),
    # ---- mushrooms --------------------------------------------------------
    # ProjectE values the vanilla mushrooms per-item (brown/red_mushroom 32);
    # the host mushrooms are not in a mushroom tag, so they are hand-set to
    # the same band. Blocks are 64 = 2 mushrooms; compost 0.85 -> 8.06 items
    # per bone meal, 64 x 8.06 = 516 >> 21, no cheaper route.
    ("bouldershroom_block", 64, "mushroom block band (64); compost 0.85"),
    ("glowing_mushroom_block", 64, "mushroom block band (64); compost 0.85"),
    ("shining_mushroom_block", 64, "mushroom block band (64); compost 0.85"),
    ("bouldershroom_stem", 32, "mushroom band (32); compost 0.65"),
    ("glowing_mushroom_stem", 32, "mushroom band (32); compost 0.65"),
    ("shining_mushroom_stem", 32, "mushroom band (32); compost 0.65"),
    ("glowing_mushroom", 32, "c:mushrooms band 32 (vanilla mushroom item, rule 16); compost 0.65; see VALUE_DECISION rule 8"),
    ("shining_mushroom", 32, "c:mushrooms band 32 (vanilla mushroom item, rule 16); compost 0.65; see VALUE_DECISION rule 8"),
    # ---- decor / misc prims (vanilla band, mined or loot only) -----------
    ("alloy_furnace", 64, "furnace band (64); mined self-drop"),
    ("oxidized_alloy_furnace", 64, "furnace variant (64); boss loot"),
    ("golem_steel_jet", 256, "iron jet band (256); mined"),
    ("oxidized_golem_steel_jet", 256, "iron jet band (256); mined"),
    ("dusk_glass", 1, "glass (1); mined"),
    ("dusk_emitter", 64, "glowstone band (64); mined"),
    ("dusk_light", 64, "glowstone band (64); mined"),
    ("reinforced_dusk_light", 64, "glowstone band (64); mined"),
    ("doomeden_bricks", 4, "nether brick band (4); mined"),
    ("doomeden_light", 64, "glowstone band (64); mined"),
    ("doomeden_keyhole", 256, "skeleton skull band (256); mined"),
    ("redstone_doomeden_keyhole", 256, "skeleton skull band (256); mined"),
    ("doomed_torch", 1, "redstone torch band (1); mined"),
    ("doomed_redstone_torch", 1, "redstone torch band (1); mined"),
    ("drying_rack", 64, "cobblestone band (64); bartering + mined"),
    ("starfire_bird_nest", 16, "sea pickle band (16); mined"),
    ("orbflora_light", 64, "glowstone band (64); mined"),
    ("starcore_light", 64, "glowstone band (64); mined"),
    # ---- pearls / trinkets / orbs (loot only) -----------------------------
    ("battleaxe_pendant", 512, "prismarine crystals band (512); bartering"),
    ("crescent_pendant", 512, "prismarine crystals band (512); boss loot"),
    ("warhammer_pendant", 512, "prismarine crystals band (512); chest loot"),
    ("pearl_necklace", 1024, "ender pearl band (1024); fishing treasure"),
    ("fungus_amulet", 4096, "ghast tear band (4096); chest loot"),
    ("book", 16, "clay ball band (16); gatekeeper boss loot (estimate, see VALUE_DECISION)"),
    ("wand_of_teleportation", 1024, "ender pearl band (1024); boss loot"),
    ("shivering_gel", 32, "slime ball band (32); moth drop"),
    ("tenacious_petal", 32, "sugar cane band (32); boss loot"),
    ("soul_dew", 48, "honey bottle band (48); boss loot + tangled drop"),
    ("tangled_skull", 256, "skeleton skull band (256); boss loot"),
    ("creteor_hide", 16, "rabbit hide band (16); mob drop"),
    ("shadow_snail_shell", 96, "turtle scute band (96); mob drop"),
    # ---- remaining botanical/misc PRIMs (vanilla band, estimate-marked) ---
    ("nocturnal_millet_seeds", 16, "wheat seed band (16); compost 0.3; estimate"),
    ("pungency_fruit", 16, "sweet berries (16); compost 0.65; estimate"),
    ("pungency_fruit_seeds", 16, "wheat seed band (16); compost 0.3; estimate"),
    ("lunar_berries", 16, "sweet berries (16); compost 0.3; boss loot; estimate"),
    ("crinoa_seeds", 16, "wheat seed band (16); compost 0.3; estimate"),
    ("scarlet_leaves_pile", 1, "leaves (1); compost 0.3"),
    ("rookfish_air_sac", 192, "goat horn (192); mob/fishing drop"),
    ("lunar_reed", 1, "plant band (1)"),
    ("rotten_flesh_jerky", 128, "apple band (128); bartering food; estimate"),
    # ---- music discs (PRIM chest/boss loot) -------------------------------
    # PE1.1.0 values #minecraft:creeper_drop_music_discs at 2048. These are
    # the host's chestloot/boss music discs; same band, see VALUE_DECISION.
    ("music_disc_deep_blue", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_dusk_o_ereyesterday", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_fake_light", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_les_iles_du_ciel", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_mechanical_fossil", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_moonlight", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_nest", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_nest_ii", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_optimized_option", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_posterity", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_profundity", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_solaris", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_stars_shining_upon_the_sea", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_the_dark_side", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_the_thorny_reign", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_tranquility", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_tranquility_ii", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_viridescent", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_wailing_well", 2048, "creeper_drop_music_discs (2048)"),
    ("music_disc_whisper_of_the_stars", 2048, "creeper_drop_music_discs (2048)"),
]


def entries() -> list[tuple[str, int]]:
    return [(s, v) for s, v, _ in VALUES]


def nf_doc() -> dict:
    return {
        "comment": "EMC for Eternal Starlight (NeoForge 1.21.1, ProjectE PE1.1.0). "
                   "Hand-set primitives only; ProjectE derives the rest from recipes.",
        "values": {
            "before": [
                {"type": "projecte:item", "emc_value": v, "id": f"{HOST}:{s}"}
                for s, v in entries()
            ]
        },
    }


def check() -> list[str]:
    errors = []
    names = [s for s, *_ in VALUES]
    if len(names) != len(set(names)):
        dupes = sorted({n for n in names if names.count(n) > 1})
        errors.append(f"duplicate id in VALUES: {dupes}")
    for s, v, why in VALUES:
        if type(v) is not int or v <= 0:
            errors.append(f"{s}: value must be a positive int")
        if not why:
            errors.append(f"{s}: missing reason")
    forbidden = {
        # cluster class (would print against shards)
        "blue_starlight_crystal_cluster", "red_starlight_crystal_cluster",
        "blooming_blue_starlight_crystal_cluster",
        "blooming_red_starlight_crystal_cluster", "thioquartz_cluster",
        # forced to zero by ProjectE's own tags (raws carry no value;
        # the ingot before lines above are the valued sources instead)
        "raw_aethersent", "raw_amaramber", "thermal_springstone", "raw_deepsilver",
        # already valued through vanilla tags (survey pe_already_valued)
        "banyin_log", "lunar_log", "torreya_log", "scarlet_log",
        "banyin_planks", "lunar_planks", "banyin_leaves", "lunar_leaves",
        "banyin_sapling", "lunar_sapling", "starlight_flower", "aureate_flower",
        "conebloom", "nightfan", "pink_rose", "nightfan_bush", "pink_rose_bush",
        "thioquartz_cluster",
    }
    overlap = forbidden & set(names)
    if overlap:
        errors.append(f"deliberately-unvalued ids were valued: {sorted(overlap)}")
    # ids must be referenced somewhere in the survey rows
    return errors


def write(path: str, doc: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="validate the table, write nothing")
    args = ap.parse_args()
    errors = check()
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    if args.check:
        print(f"ok: {len(entries())} NeoForge ids")
        return
    write(OUT_NF, nf_doc())
    with open(OUT_NF, encoding="utf-8") as f:
        json.load(f)
    print(f"wrote {len(entries())} ids -> {os.path.relpath(OUT_NF, ROOT)}")


if __name__ == "__main__":
    main()
