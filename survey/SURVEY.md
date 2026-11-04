# eternal_starlight 1.21.1 (neoforge) -- ProjectE EMC 分類台帳

emc_survey.py が実配布 jar から機械生成。値付けはしない（分類のみ）。

## サマリ

| 分類 | 件数 |
|---|---|
| PRIM | 308 |
| AUTO | 474 |
| INFUSE | 0 |
| GEAR | 121 |
| ORE_BLOCK | 22 |
| VANILLA_DROP | 4 |
| SKIP | 145 |
| ? | 37 |
| **合計** | **1111** |

件数の内訳: item lang キー 322 件 + blockstates 790 件 の和集合。

**ProjectE が既に値を持つ id: 72 件**（値を書く見込みだった分類=PRIM/AUTO/INFUSE に絞った実効件数。SKIP/GEAR/? のように元々値を書く予定が無い id がタグに乗っているだけのケースは除く）。書けば二重定義になる id は本表の備考欄「PE既定値あり」を参照。

## 本表

| id | 分類 | 根拠 | 導出元レシピ | 備考 |
|---|---|---|---|---|
| `eternal_starlight:abyssal_fire` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:abyssal_fruit` | PRIM | レシピ無し。loot table（gameplay/fishing/junk） / ブロックabyssal_kelp_plantのloot table / ブロックabyssal_kelpのloot table |  |  |
| `eternal_starlight:abyssal_geyser` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:abyssal_kelp` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:abyssal_kelp_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:abyssal_magma_block` | PRIM | レシピ無し。ブロックabyssal_magma_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:abysslate` | PRIM | レシピ無し。ブロックabyssal_geyserのloot table / ブロックabysslateの自己ドロップ（採掘） |  |  |
| `eternal_starlight:acacia_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:acacia_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (acacia_starfire_bird_aviary.json) |  |
| `eternal_starlight:accumulator` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:redstone_lamp + eternal_starlight:golem_steel_nugget + minecraft:redstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (accumulator.json) |  |
| `eternal_starlight:aethersent_arrow` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#c:nuggets/aethersent + #eternal_starlight:arrow_feathers + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (aethersent_arrow.json) | UNRESOLVED_TAG:c:nuggets/aethersent; UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:aethersent_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:aethersent_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (aethersent_block.json) |  |
| `eternal_starlight:aethersent_boots` | GEAR | vanilla タグ `minecraft:foot_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:aethersent_bottoms` | GEAR | vanilla タグ `minecraft:leg_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:aethersent_cape` | GEAR | vanilla タグ `minecraft:chest_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:aethersent_golem_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:aethersent_hood` | GEAR | vanilla タグ `minecraft:head_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:aethersent_ingot` | AUTO | バニラ型レシピ(minecraft:blasting)の産物。入力=eternal_starlight:raw_aethersent は全てvanilla/PRIM/AUTOに解決 | minecraft:blasting (aethersent_ingot_blasting_from_raw_aethersent.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:aethersent_nugget` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:aethersent_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (aethersent_nugget.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:aetherstrike_rocket` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:creteor_hide + eternal_starlight:starcore + minecraft:paper は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (aetherstrike_rocket.json) |  |
| `eternal_starlight:air_sac_arrow` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:dusted_shard + #c:rods/wooden + eternal_starlight:rookfish_air_sac は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (air_sac_arrow.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:air_sac_boots` | GEAR | vanilla タグ `minecraft:foot_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:air_sac_mask` | GEAR | vanilla タグ `minecraft:head_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:alchemist_mask` | GEAR | vanilla タグ `minecraft:head_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:alchemist_robe` | GEAR | vanilla タグ `minecraft:chest_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:algaleaves` | PRIM | レシピ無し。ブロックalgaleavesの自己ドロップ（採掘） |  |  |
| `eternal_starlight:alloy_furnace` | PRIM | レシピ無し。ブロックalloy_furnaceの自己ドロップ（採掘） |  |  |
| `eternal_starlight:amaramber_arrow` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#c:nuggets/amaramber + #eternal_starlight:arrow_feathers + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (amaramber_arrow.json) | UNRESOLVED_TAG:c:nuggets/amaramber; UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:amaramber_axe` | GEAR | vanilla タグ `minecraft:axes` に所属（道具タイプ） |  |  |
| `eternal_starlight:amaramber_brick_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:amaramber_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (amaramber_brick_slab.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:amaramber_brick_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:amaramber_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (amaramber_brick_stairs.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:amaramber_brick_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:amaramber_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (amaramber_brick_wall.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:amaramber_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:amaramber_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (amaramber_bricks.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:amaramber_candle` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#c:raw_materials/amaramber + minecraft:string は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (amaramber_candle.json) | UNRESOLVED_TAG:c:raw_materials/amaramber |
| `eternal_starlight:amaramber_candle_cake` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:amaramber_chestplate` | GEAR | vanilla タグ `minecraft:chest_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:amaramber_fire` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:amaramber_grass` | PRIM | レシピ無し。ブロックamaramber_grassの自己ドロップ（採掘） / ブロックpotted_amaramber_grassのloot table |  |  |
| `eternal_starlight:amaramber_grass_bush` | PRIM | レシピ無し。ブロックamaramber_grass_bushの自己ドロップ（採掘） |  |  |
| `eternal_starlight:amaramber_hoe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:amaramber_ingot` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:deepslate + #c:raw_materials/amaramber は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (amaramber_ingot.json) | UNRESOLVED_TAG:c:raw_materials/amaramber; レシピは他に1件存在（全2件） |
| `eternal_starlight:amaramber_lantern` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:amaramber_candle + minecraft:iron_nugget は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (amaramber_lantern.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:amaramber_mask` | GEAR | vanilla タグ `minecraft:head_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:amaramber_nugget` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:amaramber_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (amaramber_nugget.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:amaramber_pickaxe` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:amaramber_shovel` | GEAR | vanilla タグ `minecraft:shovels` に所属（道具タイプ） |  |  |
| `eternal_starlight:amaramber_sickle` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:amaramber_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:amethysia_grass` | PRIM | レシピ無し。ブロックamethysia_grassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:ashen_snow` | PRIM | レシピ無し。ブロックashen_snowの自己ドロップ（採掘） |  |  |
| `eternal_starlight:ashen_snowball` | PRIM | レシピ無し。ブロックashen_snowのloot table |  |  |
| `eternal_starlight:astral_golem_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:aureate_flower` | PRIM | レシピ無し。ブロックaureate_flowerの自己ドロップ（採掘） / ブロックpotted_aureate_flowerのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:aurora_deer_antler` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:aurora_deer_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:aurora_deer_steak` | PRIM | レシピ無し。mob aurora_deer のドロップ |  |  |
| `eternal_starlight:bamboo_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:bamboo_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (bamboo_starfire_bird_aviary.json) |  |
| `eternal_starlight:banyin_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:banyin_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_boat.json) |  |
| `eternal_starlight:banyin_button` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:banyin_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (banyin_button.json) |  |
| `eternal_starlight:banyin_chest_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:banyin_boat + minecraft:chest は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (banyin_chest_boat.json) |  |
| `eternal_starlight:banyin_door` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:banyin_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_door.json) |  |
| `eternal_starlight:banyin_fence` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:banyin_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_fence.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:banyin_fence_gate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:banyin_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_fence_gate.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:banyin_hanging_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_banyin_log + minecraft:chain は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_hanging_sign.json) |  |
| `eternal_starlight:banyin_leaves` | PRIM | レシピ無し。ブロックbanyin_leavesの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:leaves`=EMC1 |
| `eternal_starlight:banyin_log` | PRIM | レシピ無し。ブロックbanyin_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:banyin_planks` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=#eternal_starlight:banyin_logs は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (banyin_planks.json) | PE既定値あり: defaults.json: タグ`minecraft:planks`=EMC8 |
| `eternal_starlight:banyin_pressure_plate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:banyin_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_pressure_plate.json) |  |
| `eternal_starlight:banyin_roots` | PRIM | レシピ無し。ブロックbanyin_rootsの自己ドロップ（採掘） |  |  |
| `eternal_starlight:banyin_sapling` | PRIM | レシピ無し。ブロックbanyin_leavesのloot table / ブロックbanyin_saplingの自己ドロップ（採掘） / ブロックpotted_banyin_saplingのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:saplings`=EMC32 |
| `eternal_starlight:banyin_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:banyin_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_sign.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:banyin_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:banyin_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_slab.json) |  |
| `eternal_starlight:banyin_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:banyin_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_stairs.json) |  |
| `eternal_starlight:banyin_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:banyin_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_starfire_bird_aviary.json) |  |
| `eternal_starlight:banyin_trapdoor` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:banyin_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_trapdoor.json) |  |
| `eternal_starlight:banyin_wall_hanging_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:banyin_wall_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:banyin_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:banyin_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (banyin_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:battleaxe_pendant` | PRIM | レシピ無し。loot table（gameplay/stranghoul_bartering） |  |  |
| `eternal_starlight:berries_vines` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:berries_vines_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:birch_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:birch_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (birch_starfire_bird_aviary.json) |  |
| `eternal_starlight:black_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:black_dye + eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_black_yeti_fur.json) |  |
| `eternal_starlight:black_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:black_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (black_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:blazebank_grass` | PRIM | レシピ無し。ブロックblazebank_grassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:blazing_starcore_block` | PRIM | レシピ無し。ブロックblazing_starcore_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:blooming_armor_trim_smithing_template` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:blooming_blue_starlight_crystal_cluster` | PRIM | レシピ無し。ブロックblooming_blue_starlight_crystal_clusterの自己ドロップ（採掘） |  |  |
| `eternal_starlight:blooming_red_starlight_crystal_cluster` | PRIM | レシピ無し。ブロックblooming_red_starlight_crystal_clusterの自己ドロップ（採掘） |  |  |
| `eternal_starlight:blooming_shadegrieve` | PRIM | レシピ無し。ブロックblooming_shadegrieveの自己ドロップ（採掘） |  |  |
| `eternal_starlight:blossom_of_stars` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:blue_crystal_moss_block` | PRIM | レシピ無し。ブロックblue_crystal_moss_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:blue_crystal_moss_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:blue_crystal_moss_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (blue_crystal_moss_carpet.json) |  |
| `eternal_starlight:blue_crystal_roots` | PRIM | レシピ無し。ブロックblue_crystal_rootsの自己ドロップ（採掘） |  |  |
| `eternal_starlight:blue_crystalfleur` | PRIM | レシピ無し。ブロックblue_crystalfleurの自己ドロップ（採掘） / ブロックpotted_blue_crystalfleurのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:blue_crystalfleur_vine` | PRIM | レシピ無し。ブロックblue_crystalfleur_vineの自己ドロップ（採掘） |  |  |
| `eternal_starlight:blue_crystallized_lunar_log` | PRIM | レシピ無し。ブロックblue_crystallized_lunar_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:blue_starlight_crystal_block` | PRIM | レシピ無し。ブロックblue_starlight_crystal_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:blue_starlight_crystal_cluster` | PRIM | レシピ無し。ブロックblue_starlight_crystal_clusterの自己ドロップ（採掘） |  |  |
| `eternal_starlight:blue_starlight_crystal_lantern` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:blue_starlight_crystal_shard + minecraft:torch は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (blue_starlight_crystal_lantern.json) |  |
| `eternal_starlight:blue_starlight_crystal_shard` | PRIM | レシピ無し。mob crystallized_moth のドロップ / ブロックblooming_blue_starlight_crystal_clusterのloot table / ブロックblue_starlight_crystal_clusterのloot table |  |  |
| `eternal_starlight:blue_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:blue_dye + eternal_starlight:black_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_blue_yeti_fur.json) |  |
| `eternal_starlight:blue_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:blue_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (blue_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:boarwarf_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:bonemore` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:book` | PRIM | レシピ無し。loot table（bosses/the_gatekeeper） |  |  |
| `eternal_starlight:bouldershroom` | PRIM | レシピ無し。ブロックbouldershroom_blockのloot table / ブロックbouldershroomの自己ドロップ（採掘） / ブロックpotted_bouldershroomのloot table |  |  |
| `eternal_starlight:bouldershroom_block` | PRIM | レシピ無し。ブロックbouldershroom_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:bouldershroom_roots` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:bouldershroom_roots_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:bouldershroom_stem` | PRIM | レシピ無し。ブロックbouldershroom_stemの自己ドロップ（採掘） |  |  |
| `eternal_starlight:bouldershroom_stew` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:bouldershroom + eternal_starlight:glowing_mushroom + minecraft:bowl は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (bouldershroom_stew.json) |  |
| `eternal_starlight:bow_of_blood` | GEAR | 共通タグ `c:tools/bow` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:broken_doomeden_bone` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:brown_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:brown_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_brown_yeti_fur.json) |  |
| `eternal_starlight:brown_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:brown_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (brown_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:budding_thioquartz` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:butterfly_wings_amulet` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:candlash` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#c:ingots/amaramber + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (candlash.json) | UNRESOLVED_TAG:c:ingots/amaramber; UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:carved_lunaris_cactus_fruit` | PRIM | レシピ無し。ブロックcarved_lunaris_cactus_fruitの自己ドロップ（採掘） |  |  |
| `eternal_starlight:cave_moss` | PRIM | レシピ無し。mob ratlin のドロップ / ブロックcave_moss_plantのloot table / ブロックcave_moss_veinのloot table / ブロックcave_mossの自己ドロップ（採掘） |  |  |
| `eternal_starlight:cave_moss_block` | PRIM | レシピ無し。ブロックcave_moss_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:cave_moss_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cave_moss_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cave_moss_carpet.json) |  |
| `eternal_starlight:cave_moss_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:cave_moss_vein` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:chain_of_souls` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#c:nuggets + eternal_starlight:tenacious_petal + eternal_starlight:soul_dew + eternal_starlight:tenacious_vine は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (chain_of_souls.json) | UNRESOLVED_TAG:c:nuggets |
| `eternal_starlight:charged_chiseled_polished_doomeden_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:doomed_torch + eternal_starlight:chiseled_polished_doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (charged_chiseled_polished_doomeden_bricks.json) |  |
| `eternal_starlight:cherry_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:cherry_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cherry_starfire_bird_aviary.json) |  |
| `eternal_starlight:chiseled_flare_pillar` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:chiseled_golem_steel_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:golem_steel_slab は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (chiseled_golem_steel_block.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:chiseled_grimstone` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (chiseled_grimstone_from_cobbled_grimstone_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:chiseled_nebulaite_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:nebulaite_brick_slab は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (chiseled_nebulaite_bricks.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:chiseled_polished_abysslate` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:abysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (chiseled_polished_abysslate_from_abysslate_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:chiseled_polished_cryobysslate` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cryobysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (chiseled_polished_cryobysslate_from_cryobysslate_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:chiseled_polished_doomeden_bricks` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (chiseled_polished_doomeden_bricks_from_doomeden_bricks_stonecutting.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:chiseled_polished_thermabysslate` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:thermabysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (chiseled_polished_thermabysslate_from_thermabysslate_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:chiseled_radianite` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:radianite_slab は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (chiseled_radianite.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:chiseled_springstone` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (chiseled_springstone_from_springstone_stonecutting.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:chiseled_tooth_of_hunger_tiles` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:tooth_of_hunger_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (chiseled_tooth_of_hunger_tiles_from_tooth_of_hunger_tiles_stonecutting.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:chiseled_toxite` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (chiseled_toxite_from_toxite_stonecutting.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:chiseled_twilight_sandstone` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:twilight_sandstone_slab は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (chiseled_twilight_sandstone.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:chiseled_voidstone` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (chiseled_voidstone_from_cobbled_voidstone_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:cinder_brick` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=#c:buckets/lava + #c:gems/starcore + #c:gems/starcore + #c:gravels + #c:gravels + #c:gravels + #c:gravels は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (cinder_brick.json) | UNRESOLVED_TAG:c:buckets/lava; UNRESOLVED_TAG:c:gems/starcore; UNRESOLVED_TAG:c:gravels |
| `eternal_starlight:circulush` | PRIM | レシピ無し。ブロックcirculushの自己ドロップ（採掘） |  |  |
| `eternal_starlight:cobbled_grimstone` | PRIM | レシピ無し。mob grimstone_golem のドロップ / ブロックcobbled_grimstoneの自己ドロップ（採掘） / ブロックgrimstoneのloot table |  |  |
| `eternal_starlight:cobbled_grimstone_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cobbled_grimstone_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:cobbled_grimstone_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cobbled_grimstone_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:cobbled_grimstone_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cobbled_grimstone_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:cobbled_radianite` | PRIM | レシピ無し。ブロックcobbled_radianiteの自己ドロップ（採掘） / ブロックradianiteのloot table |  |  |
| `eternal_starlight:cobbled_radianite_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cobbled_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cobbled_radianite_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:cobbled_radianite_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cobbled_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cobbled_radianite_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:cobbled_radianite_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cobbled_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cobbled_radianite_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:cobbled_voidstone` | PRIM | レシピ無し。ブロックcobbled_voidstoneの自己ドロップ（採掘） / ブロックvoidstoneのloot table |  |  |
| `eternal_starlight:cobbled_voidstone_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cobbled_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cobbled_voidstone_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:cobbled_voidstone_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cobbled_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cobbled_voidstone_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:cobbled_voidstone_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cobbled_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cobbled_voidstone_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:coldsnap` | PRIM | レシピ無し。loot table（bosses/permafrost） |  |  |
| `eternal_starlight:conebloom` | PRIM | レシピ無し。ブロックconebloomの自己ドロップ（採掘） / ブロックpotted_conebloomのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:cooked_aurora_deer_steak` | AUTO | バニラ型レシピ(minecraft:campfire_cooking)の産物。入力=eternal_starlight:aurora_deer_steak は全てvanilla/PRIM/AUTOに解決 | minecraft:campfire_cooking (cooked_aurora_deer_steak_from_campfire_cooking.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:cooked_luminaris` | AUTO | バニラ型レシピ(minecraft:campfire_cooking)の産物。入力=eternal_starlight:luminaris は全てvanilla/PRIM/AUTOに解決 | minecraft:campfire_cooking (cooked_luminaris_from_campfire_cooking.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:cooked_luminofish` | AUTO | バニラ型レシピ(minecraft:campfire_cooking)の産物。入力=eternal_starlight:luminofish は全てvanilla/PRIM/AUTOに解決 | minecraft:campfire_cooking (cooked_luminofish_from_campfire_cooking.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:cooked_ratlin_meat` | AUTO | バニラ型レシピ(minecraft:campfire_cooking)の産物。入力=eternal_starlight:ratlin_meat は全てvanilla/PRIM/AUTOに解決 | minecraft:campfire_cooking (cooked_ratlin_meat_from_campfire_cooking.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:cooked_rookfish` | AUTO | バニラ型レシピ(minecraft:campfire_cooking)の産物。入力=eternal_starlight:rookfish は全てvanilla/PRIM/AUTOに解決 | minecraft:campfire_cooking (cooked_rookfish_from_campfire_cooking.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:cooked_shadow_snail_meat` | AUTO | バニラ型レシピ(minecraft:campfire_cooking)の産物。入力=eternal_starlight:shadow_snail_meat は全てvanilla/PRIM/AUTOに解決 | minecraft:campfire_cooking (cooked_shadow_snail_meat_from_campfire_cooking.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:cracked_grimstone_bricks` | AUTO | バニラ型レシピ(minecraft:smelting)の産物。入力=eternal_starlight:grimstone_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:smelting (cracked_grimstone_bricks_smelting_from_grimstone_bricks.json) |  |
| `eternal_starlight:cracked_grimstone_tiles` | AUTO | バニラ型レシピ(minecraft:smelting)の産物。入力=eternal_starlight:grimstone_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:smelting (cracked_grimstone_tiles_smelting_from_grimstone_tiles.json) |  |
| `eternal_starlight:cracked_voidstone_bricks` | AUTO | バニラ型レシピ(minecraft:smelting)の産物。入力=eternal_starlight:voidstone_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:smelting (cracked_voidstone_bricks_smelting_from_voidstone_bricks.json) |  |
| `eternal_starlight:cracked_voidstone_tiles` | AUTO | バニラ型レシピ(minecraft:smelting)の産物。入力=eternal_starlight:voidstone_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:smelting (cracked_voidstone_tiles_smelting_from_voidstone_tiles.json) |  |
| `eternal_starlight:cradlewood_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cradlewood_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_boat.json) |  |
| `eternal_starlight:cradlewood_button` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:cradlewood_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (cradlewood_button.json) |  |
| `eternal_starlight:cradlewood_chest_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:cradlewood_boat + minecraft:chest は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (cradlewood_chest_boat.json) |  |
| `eternal_starlight:cradlewood_door` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cradlewood_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_door.json) |  |
| `eternal_starlight:cradlewood_fence` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cradlewood_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_fence.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:cradlewood_fence_gate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cradlewood_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_fence_gate.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:cradlewood_hanging_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_cradlewood_log + minecraft:chain は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_hanging_sign.json) |  |
| `eternal_starlight:cradlewood_leaves` | PRIM | レシピ無し。ブロックcradlewood_leavesの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:leaves`=EMC1 |
| `eternal_starlight:cradlewood_log` | PRIM | レシピ無し。ブロックcradlewood_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:cradlewood_planks` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=#eternal_starlight:cradlewood_logs は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (cradlewood_planks.json) | PE既定値あり: defaults.json: タグ`minecraft:planks`=EMC8 |
| `eternal_starlight:cradlewood_pressure_plate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cradlewood_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_pressure_plate.json) |  |
| `eternal_starlight:cradlewood_sapling` | PRIM | レシピ無し。ブロックcradlewood_leavesのloot table / ブロックcradlewood_saplingの自己ドロップ（採掘） / ブロックpotted_cradlewood_saplingのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:saplings`=EMC32 |
| `eternal_starlight:cradlewood_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cradlewood_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_sign.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:cradlewood_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cradlewood_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_slab.json) |  |
| `eternal_starlight:cradlewood_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cradlewood_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_stairs.json) |  |
| `eternal_starlight:cradlewood_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cradlewood_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_starfire_bird_aviary.json) |  |
| `eternal_starlight:cradlewood_trapdoor` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cradlewood_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_trapdoor.json) |  |
| `eternal_starlight:cradlewood_wall_hanging_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:cradlewood_wall_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:cradlewood_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cradlewood_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cradlewood_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:crescent_grass` | PRIM | レシピ無し。ブロックcrescent_grassの自己ドロップ（採掘） / ブロックpotted_crescent_grassのloot table |  |  |
| `eternal_starlight:crescent_pendant` | PRIM | レシピ無し。loot table（bosses/lunar_monstrosity） |  |  |
| `eternal_starlight:crescent_spear` | GEAR | 共通タグ `c:tools/ranged_weapon` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:crescentleaf` | PRIM | レシピ無し。ブロックcrescentleafの自己ドロップ（採掘） |  |  |
| `eternal_starlight:creteor_hide` | PRIM | レシピ無し。mob creteor のドロップ / mob tiny_creteor のドロップ |  |  |
| `eternal_starlight:creteor_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:crimson_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:crimson_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (crimson_starfire_bird_aviary.json) |  |
| `eternal_starlight:crinoa` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: ブロックcrinoaの自己ドロップ（採掘） |  |  |
| `eternal_starlight:crinoa_bale` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:crinoa は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (crinoa_bale.json) |  |
| `eternal_starlight:crinoa_ball` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:crinoa + eternal_starlight:crinoa + eternal_starlight:lunar_berries は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (crinoa_ball.json) |  |
| `eternal_starlight:crinoa_porridge` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:crinoa + eternal_starlight:crinoa + eternal_starlight:crinoa + minecraft:bowl は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (crinoa_porridge.json) |  |
| `eternal_starlight:crinoa_seeds` | PRIM | レシピ無し。ブロックamethysia_grassのloot table / ブロックcrinoaのloot table |  |  |
| `eternal_starlight:cryobyssal_geyser` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:cryobyssal_magma_block` | PRIM | レシピ無し。ブロックcryobyssal_magma_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:cryobysslate` | PRIM | レシピ無し。ブロックcryobyssal_geyserのloot table / ブロックcryobysslateの自己ドロップ（採掘） |  |  |
| `eternal_starlight:crystal_crossbow` | GEAR | 共通タグ `c:tools/crossbow` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:crystal_greatsword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:crystalborn_catalyst` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cinder_brick + minecraft:redstone + eternal_starlight:tooth_of_hunger は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (crystalborn_catalyst.json) |  |
| `eternal_starlight:crystallized_lunar_grass` | PRIM | レシピ無し。ブロックcrystallized_lunar_grassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:crystallized_moth_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:crystallized_sand` | PRIM | レシピ無し。ブロックcrystallized_sandの自己ドロップ（採掘） |  |  |
| `eternal_starlight:crystallum_coral` | PRIM | レシピ無し。ブロックcrystallum_coralの自己ドロップ（採掘） |  |  |
| `eternal_starlight:crystallum_coral_block` | PRIM | レシピ無し。ブロックcrystallum_coral_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:crystallum_coral_fan` | PRIM | レシピ無し。ブロックcrystallum_coral_fanの自己ドロップ（採掘） |  |  |
| `eternal_starlight:crystallum_coral_wall_fan` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:cut_flare_brick_slab` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:cut_flare_brick_stairs` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:cut_flare_brick_wall` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:cut_flare_bricks` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:cut_flare_tile_slab` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:cut_flare_tile_stairs` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:cut_flare_tile_wall` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:cut_flare_tiles` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:cut_twilight_sandstone` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:twilight_sandstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cut_twilight_sandstone.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:cut_twilight_sandstone_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cut_twilight_sandstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cut_twilight_sandstone_slab.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:cut_twilight_sandstone_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cut_twilight_sandstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cut_twilight_sandstone_stairs.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:cut_twilight_sandstone_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cut_twilight_sandstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cut_twilight_sandstone_wall.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:cyan_lunar_leaves` | PRIM | レシピ無し。ブロックcyan_lunar_leavesの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:leaves`=EMC1 |
| `eternal_starlight:cyan_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:cyan_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_cyan_yeti_fur.json) |  |
| `eternal_starlight:cyan_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cyan_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (cyan_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:dagger_of_hunger` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:dark_oak_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:dark_oak_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (dark_oak_starfire_bird_aviary.json) |  |
| `eternal_starlight:dead_crystallum_coral` | PRIM | レシピ無し。ブロックdead_crystallum_coralの自己ドロップ（採掘） |  |  |
| `eternal_starlight:dead_crystallum_coral_block` | PRIM | レシピ無し。ブロックcrystallum_coral_blockのloot table / ブロックdead_crystallum_coral_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:dead_crystallum_coral_fan` | PRIM | レシピ無し。ブロックdead_crystallum_coral_fanの自己ドロップ（採掘） |  |  |
| `eternal_starlight:dead_crystallum_coral_wall_fan` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:dead_golden_coral` | PRIM | レシピ無し。ブロックdead_golden_coralの自己ドロップ（採掘） |  |  |
| `eternal_starlight:dead_golden_coral_block` | PRIM | レシピ無し。ブロックdead_golden_coral_blockの自己ドロップ（採掘） / ブロックgolden_coral_blockのloot table |  |  |
| `eternal_starlight:dead_golden_coral_fan` | PRIM | レシピ無し。ブロックdead_golden_coral_fanの自己ドロップ（採掘） |  |  |
| `eternal_starlight:dead_golden_coral_wall_fan` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:dead_lunar_bush` | PRIM | レシピ無し。ブロックdead_lunar_bushの自己ドロップ（採掘） / ブロックpotted_dead_lunar_bushのloot table |  |  |
| `eternal_starlight:dead_lunar_log` | PRIM | レシピ無し。ブロックdead_lunar_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:dead_tentacles_coral` | PRIM | レシピ無し。ブロックdead_tentacles_coralの自己ドロップ（採掘） |  |  |
| `eternal_starlight:dead_tentacles_coral_block` | PRIM | レシピ無し。ブロックdead_tentacles_coral_blockの自己ドロップ（採掘） / ブロックtentacles_coral_blockのloot table |  |  |
| `eternal_starlight:dead_tentacles_coral_fan` | PRIM | レシピ無し。ブロックdead_tentacles_coral_fanの自己ドロップ（採掘） |  |  |
| `eternal_starlight:dead_tentacles_coral_wall_fan` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:deepsilver_axe` | GEAR | vanilla タグ `minecraft:axes` に所属（道具タイプ） |  |  |
| `eternal_starlight:deepsilver_bars` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:deepsilver_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (deepsilver_bars.json) |  |
| `eternal_starlight:deepsilver_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:deepsilver_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (deepsilver_block.json) |  |
| `eternal_starlight:deepsilver_boots` | GEAR | vanilla タグ `minecraft:foot_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:deepsilver_brush` | GEAR | 共通タグ `c:tools/brush` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:deepsilver_chestplate` | GEAR | vanilla タグ `minecraft:chest_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:deepsilver_grate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:deepsilver_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (deepsilver_grate.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:deepsilver_helmet` | GEAR | vanilla タグ `minecraft:head_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:deepsilver_hoe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:deepsilver_ingot` | AUTO | バニラ型レシピ(minecraft:blasting)の産物。入力=eternal_starlight:raw_deepsilver は全てvanilla/PRIM/AUTOに解決 | minecraft:blasting (deepsilver_ingot_blasting_from_raw_deepsilver.json) | レシピは他に15件存在（全16件） |
| `eternal_starlight:deepsilver_leggings` | GEAR | vanilla タグ `minecraft:leg_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:deepsilver_nugget` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:deepsilver_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (deepsilver_nugget.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:deepsilver_pickaxe` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:deepsilver_shovel` | GEAR | vanilla タグ `minecraft:shovels` に所属（道具タイプ） |  |  |
| `eternal_starlight:deepsilver_sickle` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:deepsilver_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:desert_amethysia` | PRIM | レシピ無し。ブロックdesert_amethysiaの自己ドロップ（採掘） / ブロックpotted_desert_amethysiaのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:dimslag` | PRIM | レシピ無し。ブロックdimslagの自己ドロップ（採掘） |  |  |
| `eternal_starlight:doomed_redstone_torch` | PRIM | レシピ無し。ブロックdoomed_redstone_torchの自己ドロップ（採掘） / ブロックwall_doomed_redstone_torchのloot table |  |  |
| `eternal_starlight:doomed_torch` | PRIM | レシピ無し。ブロックdoomed_torchの自己ドロップ（採掘） / ブロックwall_doomed_torchのloot table |  |  |
| `eternal_starlight:doomeden_brick_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (doomeden_brick_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:doomeden_brick_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (doomeden_brick_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:doomeden_brick_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (doomeden_brick_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:doomeden_bricks` | PRIM | レシピ無し。ブロックdoomeden_bricksの自己ドロップ（採掘） |  |  |
| `eternal_starlight:doomeden_carrion` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:doomeden_keyhole` | PRIM | レシピ無し。ブロックdoomeden_keyholeの自己ドロップ（採掘） |  |  |
| `eternal_starlight:doomeden_light` | PRIM | レシピ無し。ブロックdoomeden_lightの自己ドロップ（採掘） |  |  |
| `eternal_starlight:doomeden_rag` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:doomeden_rapier` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:doomeden_tile_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (doomeden_tile_slab_from_doomeden_bricks_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:doomeden_tile_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (doomeden_tile_stairs_from_doomeden_bricks_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:doomeden_tile_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (doomeden_tile_wall_from_doomeden_bricks_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:doomeden_tiles` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (doomeden_tiles_from_doomeden_bricks_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:drying_rack` | PRIM | レシピ無し。loot table（gameplay/stranghoul_bartering） / ブロックdrying_rackの自己ドロップ（採掘） |  |  |
| `eternal_starlight:dusk_emitter` | PRIM | レシピ無し。ブロックdusk_emitterの自己ドロップ（採掘） |  |  |
| `eternal_starlight:dusk_glass` | PRIM | レシピ無し。ブロックdusk_glassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:dusk_light` | PRIM | レシピ無し。ブロックdusk_lightの自己ドロップ（採掘） |  |  |
| `eternal_starlight:dusk_lockbox` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:dusted_brick_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:dusted_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (dusted_brick_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:dusted_brick_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:dusted_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (dusted_brick_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:dusted_brick_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:dusted_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (dusted_brick_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:dusted_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:dusted_shard は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (dusted_bricks.json) |  |
| `eternal_starlight:dusted_gravel` | PRIM | レシピ無し。ブロックdusted_gravelの自己ドロップ（採掘） / ブロックglowing_mossy_dusted_gravelのloot table / ブロックmossy_dusted_gravelのloot table |  |  |
| `eternal_starlight:dusted_shard` | PRIM | レシピ無し。ブロックdusted_gravelのloot table / ブロックglowing_mossy_dusted_gravelのloot table / ブロックmossy_dusted_gravelのloot table |  |  |
| `eternal_starlight:eclipse_core` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:energy_block` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:energy_boomerang` | GEAR | 共通タグ `c:tools/ranged_weapon` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:energy_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:energy_transmitter` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:golem_steel_nugget + minecraft:redstone + minecraft:stone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (energy_transmitter.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:ent_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:eternal_ice` | PRIM | レシピ無し。ブロックeternal_iceの自己ドロップ（採掘） |  |  |
| `eternal_starlight:eternal_ice_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:eternal_ice は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (eternal_ice_brick_slab_from_eternal_ice_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:eternal_ice_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:eternal_ice は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (eternal_ice_brick_stairs_from_eternal_ice_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:eternal_ice_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:eternal_ice は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (eternal_ice_brick_wall_from_eternal_ice_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:eternal_ice_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:eternal_ice は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (eternal_ice_bricks.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:eternal_ice_deepsilver_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:eternal_ice_lantern` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:eternal_ice + minecraft:torch は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (eternal_ice_lantern.json) |  |
| `eternal_starlight:eternal_ice_redstone_ore` | VANILLA_DROP | バニラアイテムをドロップする鉱石ブロック（minecraft:redstone）。ProjectE本体が既に値を持つ領域のためスコープ外 |  |  |
| `eternal_starlight:eternal_ice_saltpeter_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:saltpeter_powder）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:eternal_ice_starcore_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starcore）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:eternal_ice_starlit_diamond_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starlit_diamond）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:ether` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:ether_bucket` | SKIP | バケツ（液体/mob格納用の機能アイテム）。技術的アイテム扱い |  |  |
| `eternal_starlight:etheric_eye` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:seeking_eye + #c:gems/thioquartz は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (etheric_eye.json) | UNRESOLVED_TAG:c:gems/thioquartz |
| `eternal_starlight:eye_of_doom` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:fantabud` | PRIM | レシピ無し。ブロックfantabudの自己ドロップ（採掘） |  |  |
| `eternal_starlight:fantafern` | PRIM | レシピ無し。ブロックfantafernの自己ドロップ（採掘） / ブロックpotted_fantafernのloot table |  |  |
| `eternal_starlight:fantagrass` | PRIM | レシピ無し。ブロックfantagrassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:fantasy_grass_block` | PRIM | レシピ無し。ブロックfantasy_grass_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:fantasy_grass_carpet` | PRIM | レシピ無し。ブロックfantasy_grass_carpetの自己ドロップ（採掘） |  |  |
| `eternal_starlight:fire_orchid` | PRIM | レシピ無し。ブロックfire_orchidの自己ドロップ（採掘） / ブロックpotted_fire_orchidのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:flare_brick` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:flare_brick_slab` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:flare_brick_stairs` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:flare_brick_wall` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:flare_bricks` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:flare_spawner` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:flare_tile_slab` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:flare_tile_stairs` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:flare_tile_wall` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:flare_tiles` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:flesh_grinder` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:flowglaze` | AUTO | バニラ型レシピ(minecraft:blasting)の産物。入力=eternal_starlight:raw_flowglaze は全てvanilla/PRIM/AUTOに解決 | minecraft:blasting (flowglaze_blasting_from_raw_flowglaze.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:flowglaze_axe` | GEAR | vanilla タグ `minecraft:axes` に所属（道具タイプ） |  |  |
| `eternal_starlight:flowglaze_bow` | GEAR | 共通タグ `c:tools/bow` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:flowglaze_brick_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:flowglaze_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (flowglaze_brick_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:flowglaze_brick_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:flowglaze_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (flowglaze_brick_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:flowglaze_brick_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:flowglaze_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (flowglaze_brick_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:flowglaze_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:flowglaze + eternal_starlight:flowglaze + eternal_starlight:grimstone_bricks + eternal_starlight:grimstone_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (flowglaze_bricks.json) |  |
| `eternal_starlight:flowglaze_hoe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:flowglaze_pane` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:flowglaze は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (flowglaze_pane.json) |  |
| `eternal_starlight:flowglaze_pickaxe` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:flowglaze_scythe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:flowglaze_shield` | GEAR | 共通タグ `c:tools/shield` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:flowglaze_shovel` | GEAR | vanilla タグ `minecraft:shovels` に所属（道具タイプ） |  |  |
| `eternal_starlight:flowglaze_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:flowglaze_upgrade_smithing_template` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: チェスト戦利品（cursed_garden） / チェスト戦利品（golem_forge） |  |  |
| `eternal_starlight:forge_armor_trim_smithing_template` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: loot table（bosses/starlight_golem） |  |  |
| `eternal_starlight:forgotten_nocturnal_millet` | PRIM | レシピ無し。ブロックnocturnal_millet_panicleのloot table |  |  |
| `eternal_starlight:freeze_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:frozen_bomb` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#c:gems/starcore + #c:gems/glacite + eternal_starlight:ashen_snowball は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (frozen_bomb.json) | UNRESOLVED_TAG:c:gems/glacite; UNRESOLVED_TAG:c:gems/starcore |
| `eternal_starlight:frozen_tube` | PRIM | レシピ無し。loot table（bosses/permafrost） / mob freeze のドロップ / チェスト戦利品（golem_forge） |  |  |
| `eternal_starlight:fungus_amulet` | PRIM | レシピ無し。チェスト戦利品（accessories） |  |  |
| `eternal_starlight:galactic_quiver` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:creteor_hide は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (galactic_quiver.json) |  |
| `eternal_starlight:glacite` | PRIM | レシピ無し。ブロックglaciteの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glacite_arrow` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#eternal_starlight:arrow_feathers + #c:gems/glacite + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (glacite_arrow.json) | UNRESOLVED_TAG:c:gems/glacite; UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:glacite_axe` | GEAR | vanilla タグ `minecraft:axes` に所属（道具タイプ） |  |  |
| `eternal_starlight:glacite_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:glacite_shard は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (glacite_block.json) |  |
| `eternal_starlight:glacite_boots` | GEAR | vanilla タグ `minecraft:foot_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:glacite_chestplate` | GEAR | vanilla タグ `minecraft:chest_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:glacite_helmet` | GEAR | vanilla タグ `minecraft:head_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:glacite_hoe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:glacite_leggings` | GEAR | vanilla タグ `minecraft:leg_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:glacite_pickaxe` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:glacite_scythe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:glacite_shard` | AUTO | バニラ型レシピ(minecraft:blasting)の産物。入力=eternal_starlight:glacite は全てvanilla/PRIM/AUTOに解決 | minecraft:blasting (glacite_shard_blasting_from_glacite.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:glacite_shield` | GEAR | 共通タグ `c:tools/shield` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:glacite_shovel` | GEAR | vanilla タグ `minecraft:shovels` に所属（道具タイプ） |  |  |
| `eternal_starlight:glacite_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:gladespike` | PRIM | レシピ無し。ブロックgladespikeの自己ドロップ（採掘） / ブロックpotted_gladespikeのloot table |  |  |
| `eternal_starlight:gleech_egg` | PRIM | レシピ無し。mob gleech のドロップ |  |  |
| `eternal_starlight:gleech_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:glimmerfly_bush` | PRIM | レシピ無し。ブロックglimmerfly_bushの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glintgrass` | PRIM | レシピ無し。ブロックglintgrassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glistering_bow` | GEAR | 共通タグ `c:tools/bow` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:glistering_greatsword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:glistering_morning_star` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:glistering_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:gloomcandle_root` | PRIM | レシピ無し。ブロックgloomcandle_rootの自己ドロップ（採掘） |  |  |
| `eternal_starlight:gloreed` | PRIM | レシピ無し。ブロックgloreedの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glowing_crescent_grass` | PRIM | レシピ無し。チェスト戦利品（cursed_garden） / ブロックglowing_crescent_grassの自己ドロップ（採掘） / ブロックpotted_glowing_crescent_grassのloot table |  |  |
| `eternal_starlight:glowing_grimstone` | PRIM | レシピ無し。ブロックglowing_grimstoneの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glowing_lunar_bush` | PRIM | レシピ無し。ブロックglowing_lunar_bushの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glowing_lunar_grass` | PRIM | レシピ無し。チェスト戦利品（cursed_garden） / ブロックglowing_lunar_grassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glowing_mossy_dusted_gravel` | PRIM | レシピ無し。ブロックglowing_mossy_dusted_gravelの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glowing_mushroom` | PRIM | レシピ無し。ブロックglowing_mushroom_blockのloot table / ブロックglowing_mushroomの自己ドロップ（採掘） / ブロックpotted_glowing_mushroomのloot table |  |  |
| `eternal_starlight:glowing_mushroom_block` | PRIM | レシピ無し。ブロックglowing_mushroom_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glowing_mushroom_stem` | PRIM | レシピ無し。ブロックglowing_mushroom_stemの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glowing_night_sprouts` | PRIM | レシピ無し。ブロックglowing_night_sproutsの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glowing_nightfall_mud` | PRIM | レシピ無し。ブロックglowing_nightfall_mudの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glowing_parasol_grass` | PRIM | レシピ無し。チェスト戦利品（cursed_garden） / ブロックglowing_parasol_grassの自己ドロップ（採掘） / ブロックpotted_glowing_parasol_grassのloot table |  |  |
| `eternal_starlight:glowing_voidstone` | PRIM | レシピ無し。ブロックglowing_voidstoneの自己ドロップ（採掘） |  |  |
| `eternal_starlight:glowlis` | PRIM | レシピ無し。ブロックglowlisの自己ドロップ（採掘） |  |  |
| `eternal_starlight:golden_coral` | PRIM | レシピ無し。ブロックgolden_coralの自己ドロップ（採掘） |  |  |
| `eternal_starlight:golden_coral_block` | PRIM | レシピ無し。ブロックgolden_coral_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:golden_coral_fan` | PRIM | レシピ無し。ブロックgolden_coral_fanの自己ドロップ（採掘） |  |  |
| `eternal_starlight:golden_coral_wall_fan` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:golden_grass` | PRIM | レシピ無し。ブロックgolden_grassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:golden_grass_block` | PRIM | レシピ無し。ブロックgolden_grass_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:golem_steel_bars` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:golem_steel_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (golem_steel_bars.json) |  |
| `eternal_starlight:golem_steel_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:golem_steel_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (golem_steel_block.json) |  |
| `eternal_starlight:golem_steel_crate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:chest + eternal_starlight:oxidized_golem_steel_ingot + eternal_starlight:deepsilver_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (golem_steel_crate.json) |  |
| `eternal_starlight:golem_steel_grate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:golem_steel_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (golem_steel_grate.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:golem_steel_greatsword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:golem_steel_ingot` | AUTO | バニラ型レシピ(minecraft:blasting)の産物。入力=eternal_starlight:oxidized_golem_steel_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:blasting (golem_steel_ingot_blasting_from_oxidized_golem_steel_ingot.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:golem_steel_jet` | PRIM | レシピ無し。ブロックgolem_steel_jetの自己ドロップ（採掘） |  |  |
| `eternal_starlight:golem_steel_nugget` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:golem_steel_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (golem_steel_nugget.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:golem_steel_pillar` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:golem_steel_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (golem_steel_pillar.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:golem_steel_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:golem_steel_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (golem_steel_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:golem_steel_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:golem_steel_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (golem_steel_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:golem_steel_tile_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:golem_steel_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (golem_steel_tile_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:golem_steel_tile_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:golem_steel_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (golem_steel_tile_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:golem_steel_tiles` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:golem_steel_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (golem_steel_tiles.json) |  |
| `eternal_starlight:gravity_pickaxe` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:gray_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:gray_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_gray_yeti_fur.json) |  |
| `eternal_starlight:gray_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:gray_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:green_yeti_fur_carpet|eternal_starlight:light_blue_yeti_fur_carpet|eternal_starlight:light_gray_yeti_fur_carpet|eternal_starlight:lime_yeti_fur_carpet|eternal_starlight:magenta_yeti_fur_carpet|eternal_starlight:orange_yeti_fur_carpet|eternal_starlight:pink_yeti_fur_carpet|eternal_starlight:purple_yeti_fur_carpet|eternal_starlight:red_yeti_fur_carpet|eternal_starlight:yellow_yeti_fur_carpet|eternal_starlight:white_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_gray_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:green_fantabud` | PRIM | レシピ無し。ブロックgreen_fantabudの自己ドロップ（採掘） |  |  |
| `eternal_starlight:green_fantafern` | PRIM | レシピ無し。ブロックgreen_fantafernの自己ドロップ（採掘） / ブロックpotted_green_fantafernのloot table |  |  |
| `eternal_starlight:green_fantagrass` | PRIM | レシピ無し。ブロックgreen_fantagrassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:green_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:green_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_green_yeti_fur.json) |  |
| `eternal_starlight:green_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:green_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:gray_yeti_fur_carpet|eternal_starlight:light_blue_yeti_fur_carpet|eternal_starlight:light_gray_yeti_fur_carpet|eternal_starlight:lime_yeti_fur_carpet|eternal_starlight:magenta_yeti_fur_carpet|eternal_starlight:orange_yeti_fur_carpet|eternal_starlight:pink_yeti_fur_carpet|eternal_starlight:purple_yeti_fur_carpet|eternal_starlight:red_yeti_fur_carpet|eternal_starlight:yellow_yeti_fur_carpet|eternal_starlight:white_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_green_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:grimstone` | AUTO | バニラ型レシピ(minecraft:smelting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:smelting (grimstone_smelting_from_cobbled_grimstone.json) |  |
| `eternal_starlight:grimstone_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (grimstone_brick_slab_from_cobbled_grimstone_stonecutting.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:grimstone_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (grimstone_brick_stairs_from_cobbled_grimstone_stonecutting.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:grimstone_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (grimstone_brick_wall_from_cobbled_grimstone_stonecutting.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:grimstone_bricks` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (grimstone_bricks_from_cobbled_grimstone_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:grimstone_deepsilver_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:grimstone_golem_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:grimstone_malarite_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:malarite）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:grimstone_redstone_ore` | VANILLA_DROP | バニラアイテムをドロップする鉱石ブロック（minecraft:redstone）。ProjectE本体が既に値を持つ領域のためスコープ外 |  |  |
| `eternal_starlight:grimstone_saltpeter_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:saltpeter_powder）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:grimstone_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (grimstone_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:grimstone_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (grimstone_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:grimstone_starcore_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starcore）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:grimstone_starlit_diamond_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starlit_diamond）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:grimstone_tile_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (grimstone_tile_slab_from_cobbled_grimstone_stonecutting.json) | レシピは他に5件存在（全6件） |
| `eternal_starlight:grimstone_tile_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (grimstone_tile_stairs_from_cobbled_grimstone_stonecutting.json) | レシピは他に5件存在（全6件） |
| `eternal_starlight:grimstone_tile_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (grimstone_tile_wall_from_cobbled_grimstone_stonecutting.json) | レシピは他に5件存在（全6件） |
| `eternal_starlight:grimstone_tiles` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:grimstone_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (grimstone_tiles.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:grimstone_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (grimstone_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:hanging_algaleaves` | PRIM | レシピ無し。ブロックhanging_algaleaves_plantのloot table / ブロックhanging_algaleavesの自己ドロップ（採掘） |  |  |
| `eternal_starlight:hanging_algaleaves_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:hanging_fantagrass` | PRIM | レシピ無し。ブロックhanging_fantagrassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:hanging_fantagrass_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:hanging_sacred_lanternvine` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:hanging_sacred_lanternvine_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:haze_ice` | PRIM | レシピ無し。ブロックhaze_iceの自己ドロップ（採掘） |  |  |
| `eternal_starlight:haze_ice_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:haze_ice は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (haze_ice_brick_slab_from_haze_ice_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:haze_ice_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:haze_ice は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (haze_ice_brick_stairs_from_haze_ice_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:haze_ice_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:haze_ice は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (haze_ice_brick_wall_from_haze_ice_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:haze_ice_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:haze_ice は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (haze_ice_bricks.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:haze_ice_deepsilver_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:haze_ice_lantern` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:haze_ice + minecraft:torch は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (haze_ice_lantern.json) |  |
| `eternal_starlight:haze_ice_redstone_ore` | VANILLA_DROP | バニラアイテムをドロップする鉱石ブロック（minecraft:redstone）。ProjectE本体が既に値を持つ領域のためスコープ外 |  |  |
| `eternal_starlight:haze_ice_saltpeter_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:saltpeter_powder）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:haze_ice_starcore_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starcore）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:haze_ice_starlit_diamond_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starlit_diamond）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:icicle` | PRIM | レシピ無し。ブロックicicleの自己ドロップ（採掘） |  |  |
| `eternal_starlight:jinglestem_button` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:jinglestem_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (jinglestem_button.json) |  |
| `eternal_starlight:jinglestem_chest_raft` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:jinglestem_raft + minecraft:chest は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (jinglestem_chest_raft.json) |  |
| `eternal_starlight:jinglestem_crisp` | AUTO | バニラ型レシピ(minecraft:campfire_cooking)の産物。入力=eternal_starlight:jinglestem_sapling は全てvanilla/PRIM/AUTOに解決 | minecraft:campfire_cooking (jinglestem_crisp_from_campfire_cooking.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:jinglestem_door` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_door.json) |  |
| `eternal_starlight:jinglestem_fence` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_fence.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:jinglestem_fence_gate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_fence_gate.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:jinglestem_hanging_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_jinglestem_log + minecraft:chain は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_hanging_sign.json) |  |
| `eternal_starlight:jinglestem_log` | PRIM | レシピ無し。ブロックjinglestem_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:jinglestem_planks` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=#eternal_starlight:jinglestem_logs は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (jinglestem_planks.json) | PE既定値あり: defaults.json: タグ`minecraft:planks`=EMC8 |
| `eternal_starlight:jinglestem_pressure_plate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_pressure_plate.json) |  |
| `eternal_starlight:jinglestem_raft` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_raft.json) |  |
| `eternal_starlight:jinglestem_sandwich` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_crisp + #eternal_starlight:algaleaves は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_sandwich.json) |  |
| `eternal_starlight:jinglestem_sapling` | PRIM | レシピ無し。loot table（gameplay/fishing/junk） / ブロックhanging_algaleaves_plantのloot table / ブロックhanging_algaleavesのloot table / ブロックjinglestem_saplingの自己ドロップ（採掘） / ブロックpotted_jinglestem_saplingのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:saplings`=EMC32 |
| `eternal_starlight:jinglestem_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_sign.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:jinglestem_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_slab.json) |  |
| `eternal_starlight:jinglestem_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_stairs.json) |  |
| `eternal_starlight:jinglestem_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_starfire_bird_aviary.json) |  |
| `eternal_starlight:jinglestem_trapdoor` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_trapdoor.json) |  |
| `eternal_starlight:jinglestem_wall_hanging_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:jinglestem_wall_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:jinglestem_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:jinglestem_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jinglestem_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:jingling_pickle` | PRIM | レシピ無し。ブロックjingling_pickleの自己ドロップ（採掘） |  |  |
| `eternal_starlight:jungle_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:jungle_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (jungle_starfire_bird_aviary.json) |  |
| `eternal_starlight:keeper_armor_trim_smithing_template` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:light_blue_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:light_blue_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_light_blue_yeti_fur.json) |  |
| `eternal_starlight:light_blue_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:light_blue_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:gray_yeti_fur_carpet|eternal_starlight:green_yeti_fur_carpet|eternal_starlight:light_gray_yeti_fur_carpet|eternal_starlight:lime_yeti_fur_carpet|eternal_starlight:magenta_yeti_fur_carpet|eternal_starlight:orange_yeti_fur_carpet|eternal_starlight:pink_yeti_fur_carpet|eternal_starlight:purple_yeti_fur_carpet|eternal_starlight:red_yeti_fur_carpet|eternal_starlight:yellow_yeti_fur_carpet|eternal_starlight:white_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_light_blue_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:light_gray_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:light_gray_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_light_gray_yeti_fur.json) |  |
| `eternal_starlight:light_gray_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:light_gray_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:gray_yeti_fur_carpet|eternal_starlight:green_yeti_fur_carpet|eternal_starlight:light_blue_yeti_fur_carpet|eternal_starlight:lime_yeti_fur_carpet|eternal_starlight:magenta_yeti_fur_carpet|eternal_starlight:orange_yeti_fur_carpet|eternal_starlight:pink_yeti_fur_carpet|eternal_starlight:purple_yeti_fur_carpet|eternal_starlight:red_yeti_fur_carpet|eternal_starlight:yellow_yeti_fur_carpet|eternal_starlight:white_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_light_gray_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:lime_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:lime_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_lime_yeti_fur.json) |  |
| `eternal_starlight:lime_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:lime_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:gray_yeti_fur_carpet|eternal_starlight:green_yeti_fur_carpet|eternal_starlight:light_blue_yeti_fur_carpet|eternal_starlight:light_gray_yeti_fur_carpet|eternal_starlight:magenta_yeti_fur_carpet|eternal_starlight:orange_yeti_fur_carpet|eternal_starlight:pink_yeti_fur_carpet|eternal_starlight:purple_yeti_fur_carpet|eternal_starlight:red_yeti_fur_carpet|eternal_starlight:yellow_yeti_fur_carpet|eternal_starlight:white_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_lime_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:living_arm` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:lonestar_skeleton_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:loot_bag` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:loot_chest` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:lumenstem` | PRIM | レシピ無し。ブロックlumenstem_plantのloot table / ブロックlumenstemの自己ドロップ（採掘） |  |  |
| `eternal_starlight:lumenstem_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:luminaris` | PRIM | レシピ無し。loot table（gameplay/fishing/fish） / mob luminaris のドロップ |  |  |
| `eternal_starlight:luminaris_bucket` | SKIP | バケツ（液体/mob格納用の機能アイテム）。技術的アイテム扱い |  |  |
| `eternal_starlight:luminaris_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:luminis` | PRIM | レシピ無し。ブロックluminisの自己ドロップ（採掘） |  |  |
| `eternal_starlight:luminofish` | PRIM | レシピ無し。loot table（gameplay/fishing/fish） / mob luminofish のドロップ |  |  |
| `eternal_starlight:luminofish_bucket` | SKIP | バケツ（液体/mob格納用の機能アイテム）。技術的アイテム扱い |  |  |
| `eternal_starlight:luminofish_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:lunar_berries` | PRIM | レシピ無し。loot table（bosses/boss_common） / mob ent のドロップ / チェスト戦利品（cursed_garden） / チェスト戦利品（golem_forge） / ブロックberries_vines_plantのloot table / ブロックberries_vinesのloot table / ブロックcyan_lunar_leavesのloot table / ブロックlunar_leavesのloot table / ブロックpurple_lunar_leavesのloot table |  |  |
| `eternal_starlight:lunar_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_boat.json) |  |
| `eternal_starlight:lunar_bush` | PRIM | レシピ無し。ブロックlunar_bushの自己ドロップ（採掘） |  |  |
| `eternal_starlight:lunar_button` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:lunar_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (lunar_button.json) |  |
| `eternal_starlight:lunar_chest_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:lunar_boat + minecraft:chest は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (lunar_chest_boat.json) |  |
| `eternal_starlight:lunar_door` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_door.json) |  |
| `eternal_starlight:lunar_fence` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_fence.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:lunar_fence_gate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_fence_gate.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:lunar_grass` | PRIM | レシピ無し。ブロックlunar_grassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:lunar_hanging_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_lunar_log + minecraft:chain は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_hanging_sign.json) |  |
| `eternal_starlight:lunar_leaves` | PRIM | レシピ無し。ブロックlunar_leavesの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:leaves`=EMC1 |
| `eternal_starlight:lunar_log` | PRIM | レシピ無し。ブロックlunar_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:lunar_mat` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_mosaic は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_mat.json) |  |
| `eternal_starlight:lunar_monstrosity_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:lunar_monstrosity_spawner` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:lunar_mosaic` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:tenacious_petal は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_mosaic.json) |  |
| `eternal_starlight:lunar_mosaic_fence` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_mosaic + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_mosaic_fence.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:lunar_mosaic_fence_gate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_mosaic + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_mosaic_fence_gate.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:lunar_mosaic_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_mosaic は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_mosaic_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:lunar_mosaic_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_mosaic は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_mosaic_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:lunar_planks` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=#eternal_starlight:lunar_logs は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (lunar_planks.json) | PE既定値あり: defaults.json: タグ`minecraft:planks`=EMC8 |
| `eternal_starlight:lunar_pressure_plate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_pressure_plate.json) |  |
| `eternal_starlight:lunar_reed` | PRIM | レシピ無し。ブロックlunar_reedの自己ドロップ（採掘） |  |  |
| `eternal_starlight:lunar_sapling` | PRIM | レシピ無し。ブロックcyan_lunar_leavesのloot table / ブロックlunar_leavesのloot table / ブロックlunar_saplingの自己ドロップ（採掘） / ブロックpotted_lunar_saplingのloot table / ブロックpurple_lunar_leavesのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:saplings`=EMC32 |
| `eternal_starlight:lunar_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_sign.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:lunar_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_slab.json) |  |
| `eternal_starlight:lunar_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_stairs.json) |  |
| `eternal_starlight:lunar_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_starfire_bird_aviary.json) |  |
| `eternal_starlight:lunar_trapdoor` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_trapdoor.json) |  |
| `eternal_starlight:lunar_vine` | PRIM | レシピ無し。ブロックlunar_vineの自己ドロップ（採掘） |  |  |
| `eternal_starlight:lunar_wall_hanging_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:lunar_wall_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:lunar_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunar_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunar_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:lunaris_cactus` | PRIM | レシピ無し。ブロックlunaris_cactusの自己ドロップ（採掘） |  |  |
| `eternal_starlight:lunaris_cactus_fruit` | PRIM | レシピ無し。ブロックlunaris_cactusのloot table |  |  |
| `eternal_starlight:lunaris_cactus_fruit_lantern` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:carved_lunaris_cactus_fruit + eternal_starlight:amaramber_candle は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (lunaris_cactus_fruit_lantern.json) |  |
| `eternal_starlight:lunaris_cactus_gel` | AUTO | バニラ型レシピ(minecraft:campfire_cooking)の産物。入力=eternal_starlight:lunaris_cactus_fruit は全てvanilla/PRIM/AUTOに解決 | minecraft:campfire_cooking (lunaris_cactus_gel_from_campfire_cooking.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:lunaris_cactus_gel_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:lunaris_cactus_gel は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (lunaris_cactus_gel_block.json) |  |
| `eternal_starlight:magenta_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:magenta_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_magenta_yeti_fur.json) |  |
| `eternal_starlight:magenta_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:magenta_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:gray_yeti_fur_carpet|eternal_starlight:green_yeti_fur_carpet|eternal_starlight:light_blue_yeti_fur_carpet|eternal_starlight:light_gray_yeti_fur_carpet|eternal_starlight:lime_yeti_fur_carpet|eternal_starlight:orange_yeti_fur_carpet|eternal_starlight:pink_yeti_fur_carpet|eternal_starlight:purple_yeti_fur_carpet|eternal_starlight:red_yeti_fur_carpet|eternal_starlight:yellow_yeti_fur_carpet|eternal_starlight:white_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_magenta_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:malarite` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: mob stranghoul のドロップ / ブロックgrimstone_malarite_oreのloot table / ブロックnightfall_mud_malarite_oreのloot table / ブロックpacked_nightfall_mud_malarite_oreのloot table / ブロックvoidstone_malarite_oreのloot table |  |  |
| `eternal_starlight:malarite_arrow` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#c:gems/malarite + #eternal_starlight:arrow_feathers + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (malarite_arrow.json) | UNRESOLVED_TAG:c:gems/malarite; UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:malarite_axe` | GEAR | vanilla タグ `minecraft:axes` に所属（道具タイプ） |  |  |
| `eternal_starlight:malarite_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:malarite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (malarite_block.json) |  |
| `eternal_starlight:malarite_hoe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:malarite_pickaxe` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:malarite_shovel` | GEAR | vanilla タグ `minecraft:shovels` に所属（道具タイプ） |  |  |
| `eternal_starlight:malarite_sickle` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:malarite_spear` | GEAR | 共通タグ `c:tools/ranged_weapon` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:malarite_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:mangrove_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:mangrove_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (mangrove_starfire_bird_aviary.json) |  |
| `eternal_starlight:marimold` | PRIM | レシピ無し。ブロックmarimold_blockのloot table / ブロックmarimoldの自己ドロップ（採掘） |  |  |
| `eternal_starlight:marimold_block` | PRIM | レシピ無し。ブロックmarimold_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:marimold_stem` | PRIM | レシピ無し。ブロックmarimold_stemの自己ドロップ（採掘） |  |  |
| `eternal_starlight:mauve_fern` | PRIM | レシピ無し。ブロックmauve_fernの自己ドロップ（採掘） |  |  |
| `eternal_starlight:mechanical_crossbow` | GEAR | 共通タグ `c:tools/crossbow` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:mechanical_spawner` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:molten_stellagmite` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:molten_stellagmite_slab` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:molten_stellagmite_stairs` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:molten_stellagmite_wall` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:moonlight_bush` | PRIM | レシピ無し。ブロックmoonlight_bushの自己ドロップ（採掘） |  |  |
| `eternal_starlight:moonlight_duckweed` | PRIM | レシピ無し。loot table（gameplay/fishing/junk） / ブロックmoonlight_duckweedの自己ドロップ（採掘） |  |  |
| `eternal_starlight:moonlight_lily_pad` | PRIM | レシピ無し。loot table（gameplay/fishing/junk） / ブロックmoonlight_lily_padの自己ドロップ（採掘） |  |  |
| `eternal_starlight:moonring_bow` | GEAR | 共通タグ `c:tools/bow` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:moonring_greatsword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:mossy_dusted_gravel` | PRIM | レシピ無し。ブロックmossy_dusted_gravelの自己ドロップ（採掘） |  |  |
| `eternal_starlight:muddy_banyin_roots` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:banyin_roots + eternal_starlight:nightfall_mud は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (muddy_banyin_roots.json) |  |
| `eternal_starlight:music_disc_brisk` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:music_disc_deep_blue` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_dusk_o_ereyesterday` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_ether_rain` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:music_disc_fake_light` | PRIM | レシピ無し。loot table（bosses/lunar_monstrosity） |  |  |
| `eternal_starlight:music_disc_les_iles_du_ciel` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_mechanical_fossil` | PRIM | レシピ無し。loot table（bosses/starlight_golem） |  |  |
| `eternal_starlight:music_disc_moonlight` | PRIM | レシピ無し。loot table（bosses/lunar_monstrosity） |  |  |
| `eternal_starlight:music_disc_nest` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_nest_ii` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_optimized_option` | PRIM | レシピ無し。loot table（bosses/the_gatekeeper） |  |  |
| `eternal_starlight:music_disc_posterity` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_profundity` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_sacred_desert` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:music_disc_solaris` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_spirit` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:music_disc_stars_shining_upon_the_sea` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_the_dark_side` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_the_thorny_reign` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_tranquility` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_tranquility_ii` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_viridescent` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_wailing_well` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:music_disc_whisper_of_the_stars` | PRIM | レシピ無し。チェスト戦利品（music_discs） |  |  |
| `eternal_starlight:nebulaite` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:raw_aethersent + minecraft:deepslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (nebulaite.json) |  |
| `eternal_starlight:nebulaite_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:nebulaite は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (nebulaite_brick_slab_from_nebulaite_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:nebulaite_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:nebulaite は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (nebulaite_brick_stairs_from_nebulaite_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:nebulaite_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:nebulaite は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (nebulaite_brick_wall_from_nebulaite_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:nebulaite_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:nebulaite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (nebulaite_bricks.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:night_sprouts` | PRIM | レシピ無し。ブロックnight_sproutsの自己ドロップ（採掘） |  |  |
| `eternal_starlight:nightfall_dirt` | PRIM | レシピ無し。ブロックgolden_grass_blockのloot table / ブロックnightfall_dirt_pathのloot table / ブロックnightfall_dirtの自己ドロップ（採掘） / ブロックnightfall_farmlandのloot table / ブロックnightfall_grass_blockのloot table / ブロックnightfall_podzolのloot table / ブロックtenacious_nightfall_grass_blockのloot table |  |  |
| `eternal_starlight:nightfall_dirt_path` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:nightfall_farmland` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:nightfall_grass_block` | PRIM | レシピ無し。ブロックnightfall_grass_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:nightfall_mud` | PRIM | レシピ無し。ブロックfantasy_grass_blockのloot table / ブロックnightfall_mudの自己ドロップ（採掘） |  |  |
| `eternal_starlight:nightfall_mud_brick_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:nightfall_mud_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (nightfall_mud_brick_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:nightfall_mud_brick_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:nightfall_mud_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (nightfall_mud_brick_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:nightfall_mud_brick_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:nightfall_mud_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (nightfall_mud_brick_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:nightfall_mud_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:packed_nightfall_mud は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (nightfall_mud_bricks.json) |  |
| `eternal_starlight:nightfall_mud_deepsilver_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:nightfall_mud_malarite_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:malarite）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:nightfall_podzol` | PRIM | レシピ無し。ブロックnightfall_podzolの自己ドロップ（採掘） |  |  |
| `eternal_starlight:nightfall_spider_eye` | PRIM | レシピ無し。mob nightfall_spider のドロップ |  |  |
| `eternal_starlight:nightfall_spider_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:nightfan` | PRIM | レシピ無し。ブロックnightfanの自己ドロップ（採掘） / ブロックpotted_nightfanのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:nightfan_bush` | PRIM | レシピ無し。ブロックnightfan_bushの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:tall_flowers`=EMC32 |
| `eternal_starlight:nocturnal_millet` | PRIM | レシピ無し。ブロックnocturnal_millet_panicleのloot table |  |  |
| `eternal_starlight:nocturnal_millet_panicle` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:nocturnal_millet_seeds` | PRIM | レシピ無し。ブロックnocturnal_millet_panicleのloot table / ブロックnocturnal_millet_stalkのloot table / ブロックthioquartz_blockのloot table |  |  |
| `eternal_starlight:nocturnal_millet_stalk` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:northland_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:northland_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_boat.json) |  |
| `eternal_starlight:northland_button` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:northland_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (northland_button.json) |  |
| `eternal_starlight:northland_chest_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:northland_boat + minecraft:chest は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (northland_chest_boat.json) |  |
| `eternal_starlight:northland_door` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:northland_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_door.json) |  |
| `eternal_starlight:northland_fence` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:northland_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_fence.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:northland_fence_gate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:northland_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_fence_gate.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:northland_hanging_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_northland_log + minecraft:chain は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_hanging_sign.json) |  |
| `eternal_starlight:northland_leaves` | PRIM | レシピ無し。ブロックnorthland_leavesの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:leaves`=EMC1 |
| `eternal_starlight:northland_log` | PRIM | レシピ無し。ブロックnorthland_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:northland_planks` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=#eternal_starlight:northland_logs は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (northland_planks.json) | PE既定値あり: defaults.json: タグ`minecraft:planks`=EMC8 |
| `eternal_starlight:northland_pressure_plate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:northland_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_pressure_plate.json) |  |
| `eternal_starlight:northland_sapling` | PRIM | レシピ無し。ブロックnorthland_leavesのloot table / ブロックnorthland_saplingの自己ドロップ（採掘） / ブロックpotted_northland_saplingのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:saplings`=EMC32 |
| `eternal_starlight:northland_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:northland_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_sign.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:northland_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:northland_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_slab.json) |  |
| `eternal_starlight:northland_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:northland_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_stairs.json) |  |
| `eternal_starlight:northland_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:northland_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_starfire_bird_aviary.json) |  |
| `eternal_starlight:northland_trapdoor` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:northland_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_trapdoor.json) |  |
| `eternal_starlight:northland_wall_hanging_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:northland_wall_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:northland_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:northland_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (northland_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:oak_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:oak_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (oak_starfire_bird_aviary.json) |  |
| `eternal_starlight:orange_scarlet_bud` | PRIM | レシピ無し。ブロックorange_scarlet_budの自己ドロップ（採掘） |  |  |
| `eternal_starlight:orange_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:orange_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_orange_yeti_fur.json) |  |
| `eternal_starlight:orange_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:orange_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:gray_yeti_fur_carpet|eternal_starlight:green_yeti_fur_carpet|eternal_starlight:light_blue_yeti_fur_carpet|eternal_starlight:light_gray_yeti_fur_carpet|eternal_starlight:lime_yeti_fur_carpet|eternal_starlight:magenta_yeti_fur_carpet|eternal_starlight:pink_yeti_fur_carpet|eternal_starlight:purple_yeti_fur_carpet|eternal_starlight:red_yeti_fur_carpet|eternal_starlight:yellow_yeti_fur_carpet|eternal_starlight:white_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_orange_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:orb_of_prophecy` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:blue_starlight_crystal_shard + minecraft:glass は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (orb_of_prophecy.json) |  |
| `eternal_starlight:orbflora` | PRIM | レシピ無し。ブロックorbflora_plantのloot table / ブロックorbfloraの自己ドロップ（採掘） |  |  |
| `eternal_starlight:orbflora_light` | PRIM | レシピ無し。ブロックorbflora_lightの自己ドロップ（採掘） |  |  |
| `eternal_starlight:orbflora_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:oxidized_alloy_furnace` | PRIM | レシピ無し。loot table（bosses/starlight_golem） / ブロックoxidized_alloy_furnaceの自己ドロップ（採掘） |  |  |
| `eternal_starlight:oxidized_chiseled_golem_steel_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:oxidized_golem_steel_slab は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (oxidized_chiseled_golem_steel_block.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:oxidized_golem_steel_bars` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:oxidized_golem_steel_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (oxidized_golem_steel_bars.json) |  |
| `eternal_starlight:oxidized_golem_steel_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:oxidized_golem_steel_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (oxidized_golem_steel_block.json) |  |
| `eternal_starlight:oxidized_golem_steel_grate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:oxidized_golem_steel_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (oxidized_golem_steel_grate.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:oxidized_golem_steel_ingot` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: loot table（bosses/starlight_golem） / チェスト戦利品（golem_forge） |  |  |
| `eternal_starlight:oxidized_golem_steel_jet` | PRIM | レシピ無し。ブロックoxidized_golem_steel_jetの自己ドロップ（採掘） |  |  |
| `eternal_starlight:oxidized_golem_steel_nugget` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:oxidized_golem_steel_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (oxidized_golem_steel_nugget.json) |  |
| `eternal_starlight:oxidized_golem_steel_pillar` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:oxidized_golem_steel_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (oxidized_golem_steel_pillar.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:oxidized_golem_steel_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:oxidized_golem_steel_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (oxidized_golem_steel_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:oxidized_golem_steel_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:oxidized_golem_steel_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (oxidized_golem_steel_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:oxidized_golem_steel_tile_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:oxidized_golem_steel_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (oxidized_golem_steel_tile_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:oxidized_golem_steel_tile_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:oxidized_golem_steel_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (oxidized_golem_steel_tile_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:oxidized_golem_steel_tiles` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:oxidized_golem_steel_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (oxidized_golem_steel_tiles.json) |  |
| `eternal_starlight:packed_nightfall_mud` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:nightfall_mud + eternal_starlight:crinoa は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (packed_nightfall_mud.json) |  |
| `eternal_starlight:packed_nightfall_mud_deepsilver_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:packed_nightfall_mud_malarite_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:malarite）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:parasol_grass` | PRIM | レシピ無し。ブロックparasol_grassの自己ドロップ（採掘） / ブロックpotted_parasol_grassのloot table |  |  |
| `eternal_starlight:pearl_necklace` | PRIM | レシピ無し。loot table（gameplay/fishing/treasure） |  |  |
| `eternal_starlight:permafrost_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:permafrost_spawner` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:petal_scythe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:pink_rose` | PRIM | レシピ無し。ブロックpink_roseの自己ドロップ（採掘） / ブロックpotted_pink_roseのloot table |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:pink_rose_bush` | PRIM | レシピ無し。ブロックpink_rose_bushの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:tall_flowers`=EMC32 |
| `eternal_starlight:pink_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:pink_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_pink_yeti_fur.json) |  |
| `eternal_starlight:pink_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:pink_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:gray_yeti_fur_carpet|eternal_starlight:green_yeti_fur_carpet|eternal_starlight:light_blue_yeti_fur_carpet|eternal_starlight:light_gray_yeti_fur_carpet|eternal_starlight:lime_yeti_fur_carpet|eternal_starlight:magenta_yeti_fur_carpet|eternal_starlight:orange_yeti_fur_carpet|eternal_starlight:purple_yeti_fur_carpet|eternal_starlight:red_yeti_fur_carpet|eternal_starlight:yellow_yeti_fur_carpet|eternal_starlight:white_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_pink_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:polished_abysslate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:abysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_abysslate.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:polished_abysslate_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:abysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_abysslate_brick_slab_from_abysslate_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_abysslate_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:abysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_abysslate_brick_stairs_from_abysslate_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_abysslate_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:abysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_abysslate_brick_wall_from_abysslate_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_abysslate_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_abysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_abysslate_bricks.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_abysslate_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_abysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_abysslate_slab.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_abysslate_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_abysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_abysslate_stairs.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_abysslate_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_abysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_abysslate_wall.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_cryobysslate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:cryobysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_cryobysslate.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:polished_cryobysslate_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cryobysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_cryobysslate_brick_slab_from_cryobysslate_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_cryobysslate_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cryobysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_cryobysslate_brick_stairs_from_cryobysslate_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_cryobysslate_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cryobysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_cryobysslate_brick_wall_from_cryobysslate_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_cryobysslate_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_cryobysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_cryobysslate_bricks.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_cryobysslate_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_cryobysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_cryobysslate_slab.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_cryobysslate_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_cryobysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_cryobysslate_stairs.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_cryobysslate_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_cryobysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_cryobysslate_wall.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_doomeden_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_doomeden_brick_slab_from_doomeden_bricks_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_doomeden_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_doomeden_brick_stairs_from_doomeden_bricks_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_doomeden_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_doomeden_brick_wall_from_doomeden_bricks_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_doomeden_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:doomeden_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_doomeden_bricks.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:polished_grimstone` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_grimstone.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_grimstone_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_grimstone_slab.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_grimstone_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_grimstone_stairs.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_grimstone_tile_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_grimstone_tile_slab_from_cobbled_grimstone_stonecutting.json) | レシピは他に6件存在（全7件） |
| `eternal_starlight:polished_grimstone_tile_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_grimstone_tile_stairs_from_cobbled_grimstone_stonecutting.json) | レシピは他に6件存在（全7件） |
| `eternal_starlight:polished_grimstone_tile_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_grimstone_tile_wall_from_cobbled_grimstone_stonecutting.json) | レシピは他に6件存在（全7件） |
| `eternal_starlight:polished_grimstone_tiles` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_grimstone_tiles_from_cobbled_grimstone_stonecutting.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:polished_grimstone_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_grimstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_grimstone_wall.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_radianite` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_radianite_from_cobbled_radianite_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_radianite_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_radianite_slab.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_radianite_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_radianite_stairs.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_radianite_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_radianite_wall.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_springstone` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_springstone.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:polished_springstone_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_springstone_slab.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_springstone_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_springstone_stairs.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_springstone_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_springstone_wall.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_stellagmite` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stellagmite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_stellagmite.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:polished_stellagmite_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_stellagmite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_stellagmite_slab.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_stellagmite_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_stellagmite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_stellagmite_stairs.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_stellagmite_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_stellagmite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_stellagmite_wall.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_thermabysslate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:thermabysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_thermabysslate.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:polished_thermabysslate_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:polished_thermabysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_thermabysslate_brick_slab_from_polished_thermabysslate_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_thermabysslate_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:polished_thermabysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_thermabysslate_brick_stairs_from_polished_thermabysslate_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_thermabysslate_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:polished_thermabysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_thermabysslate_brick_wall_from_polished_thermabysslate_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_thermabysslate_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_thermabysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_thermabysslate_bricks.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_thermabysslate_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_thermabysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_thermabysslate_slab.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_thermabysslate_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_thermabysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_thermabysslate_stairs.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_thermabysslate_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_thermabysslate は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_thermabysslate_wall.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_toxite` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_toxite.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:polished_toxite_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_toxite_slab.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_toxite_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_toxite_stairs.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_toxite_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_toxite_wall.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_voidstone` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (polished_voidstone_from_cobbled_voidstone_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:polished_voidstone_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_voidstone_slab.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_voidstone_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_voidstone_stairs.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:polished_voidstone_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (polished_voidstone_wall.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:popped_nocturnal_millet_bucket` | SKIP | バケツ（液体/mob格納用の機能アイテム）。技術的アイテム扱い |  |  |
| `eternal_starlight:potted_amaramber_grass` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_aureate_flower` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_banyin_sapling` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_blue_crystalfleur` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_bouldershroom` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_conebloom` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_cradlewood_sapling` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_crescent_grass` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_dead_lunar_bush` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_desert_amethysia` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_fantafern` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_fire_orchid` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_gladespike` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_glowing_crescent_grass` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_glowing_mushroom` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_glowing_parasol_grass` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_green_fantafern` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_jinglestem_sapling` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_lunar_sapling` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_nightfan` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_northland_sapling` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_parasol_grass` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_pink_rose` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_red_crystalfleur` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_red_velvetumoss_flower` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_sacred_starlight_flower` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_scarlet_sapling` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_shining_mushroom` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_starlight_flower` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_starlight_torchflower` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_sunset_thornbloom` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_swamp_rose` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_torreya_sapling` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_vividstalk` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_whisperbloom` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_withered_desert_amethysia` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:potted_withered_starlight_flower` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:pungency_fruit` | PRIM | レシピ無し。loot table（gameplay/stranghoul_bartering） / mob stranghoul のドロップ / ブロックpungency_fruit_vinesのloot table |  |  |
| `eternal_starlight:pungency_fruit_axe` | GEAR | vanilla タグ `minecraft:axes` に所属（道具タイプ） |  |  |
| `eternal_starlight:pungency_fruit_seeds` | PRIM | レシピ無し。loot table（gameplay/stranghoul_bartering） / mob stranghoul のドロップ / ブロックpungency_fruit_vinesのloot table |  |  |
| `eternal_starlight:pungency_fruit_spear` | GEAR | 共通タグ `c:tools/ranged_weapon` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:pungency_fruit_upgrade_smithing_template` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: loot table（gameplay/stranghoul_bartering） |  |  |
| `eternal_starlight:pungency_fruit_vines` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:pungency_stew` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:pungency_fruit + minecraft:rotten_flesh + minecraft:bowl は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (pungency_stew.json) |  |
| `eternal_starlight:purple_lunar_leaves` | PRIM | レシピ無し。ブロックpurple_lunar_leavesの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:leaves`=EMC1 |
| `eternal_starlight:purple_scarlet_bud` | PRIM | レシピ無し。ブロックpurple_scarlet_budの自己ドロップ（採掘） |  |  |
| `eternal_starlight:purple_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:purple_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_purple_yeti_fur.json) |  |
| `eternal_starlight:purple_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:purple_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:gray_yeti_fur_carpet|eternal_starlight:green_yeti_fur_carpet|eternal_starlight:light_blue_yeti_fur_carpet|eternal_starlight:light_gray_yeti_fur_carpet|eternal_starlight:lime_yeti_fur_carpet|eternal_starlight:magenta_yeti_fur_carpet|eternal_starlight:orange_yeti_fur_carpet|eternal_starlight:pink_yeti_fur_carpet|eternal_starlight:red_yeti_fur_carpet|eternal_starlight:yellow_yeti_fur_carpet|eternal_starlight:white_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_purple_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:radianite` | AUTO | バニラ型レシピ(minecraft:smelting)の産物。入力=eternal_starlight:cobbled_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:smelting (radianite_smelting_from_cobbled_radianite.json) |  |
| `eternal_starlight:radianite_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (radianite_brick_slab_from_cobbled_radianite_stonecutting.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:radianite_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (radianite_brick_stairs_from_cobbled_radianite_stonecutting.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:radianite_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (radianite_brick_wall_from_cobbled_radianite_stonecutting.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:radianite_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (radianite_bricks.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:radianite_pillar` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (radianite_pillar.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:radianite_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (radianite_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:radianite_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (radianite_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:radianite_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:radianite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (radianite_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:rage_of_stars` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:ratlin_meat` | PRIM | レシピ無し。mob ratlin のドロップ |  |  |
| `eternal_starlight:ratlin_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:raw_aethersent` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: loot table（gameplay/fishing/treasure） / mob aethersent_golem のドロップ / mob creteor のドロップ / mob tiny_creteor のドロップ |  | PE強制0: c:raw_materials |
| `eternal_starlight:raw_aethersent_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:raw_aethersent は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (raw_aethersent_block.json) |  |
| `eternal_starlight:raw_amaramber` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: ブロックtorreya_campfireのloot table |  | PE強制0: c:raw_materials |
| `eternal_starlight:raw_amaramber_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:raw_amaramber は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (raw_amaramber_block.json) |  |
| `eternal_starlight:raw_deepsilver` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: ブロックeternal_ice_deepsilver_oreのloot table / ブロックgrimstone_deepsilver_oreのloot table / ブロックhaze_ice_deepsilver_oreのloot table / ブロックnightfall_mud_deepsilver_oreのloot table / ブロックpacked_nightfall_mud_deepsilver_oreのloot table / ブロックvoidstone_deepsilver_oreのloot table |  |  |
| `eternal_starlight:raw_deepsilver_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:raw_deepsilver は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (raw_deepsilver_block.json) |  |
| `eternal_starlight:raw_flowglaze` | PRIM | レシピ無し。ブロックraw_flowglazeの自己ドロップ（採掘） |  |  |
| `eternal_starlight:red_crystal_moss_block` | PRIM | レシピ無し。ブロックred_crystal_moss_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:red_crystal_moss_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:red_crystal_moss_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (red_crystal_moss_carpet.json) |  |
| `eternal_starlight:red_crystal_roots` | PRIM | レシピ無し。ブロックred_crystal_rootsの自己ドロップ（採掘） |  |  |
| `eternal_starlight:red_crystalfleur` | PRIM | レシピ無し。ブロックpotted_red_crystalfleurのloot table / ブロックred_crystalfleurの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:red_crystalfleur_vine` | PRIM | レシピ無し。ブロックred_crystalfleur_vineの自己ドロップ（採掘） |  |  |
| `eternal_starlight:red_crystallized_lunar_log` | PRIM | レシピ無し。ブロックred_crystallized_lunar_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:red_scarlet_bud` | PRIM | レシピ無し。ブロックred_scarlet_budの自己ドロップ（採掘） |  |  |
| `eternal_starlight:red_starlight_crystal_block` | PRIM | レシピ無し。ブロックred_starlight_crystal_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:red_starlight_crystal_cluster` | PRIM | レシピ無し。ブロックred_starlight_crystal_clusterの自己ドロップ（採掘） |  |  |
| `eternal_starlight:red_starlight_crystal_lantern` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:red_starlight_crystal_shard + minecraft:torch は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (red_starlight_crystal_lantern.json) |  |
| `eternal_starlight:red_starlight_crystal_shard` | PRIM | レシピ無し。mob crystallized_moth のドロップ / ブロックblooming_red_starlight_crystal_clusterのloot table / ブロックred_starlight_crystal_clusterのloot table |  |  |
| `eternal_starlight:red_velvetumoss` | PRIM | レシピ無し。ブロックred_velvetumossの自己ドロップ（採掘） |  |  |
| `eternal_starlight:red_velvetumoss_flower` | PRIM | レシピ無し。ブロックpotted_red_velvetumoss_flowerのloot table / ブロックred_velvetumoss_flowerの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:red_velvetumoss_villi` | PRIM | レシピ無し。ブロックred_velvetumoss_villiの自己ドロップ（採掘） |  |  |
| `eternal_starlight:red_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:red_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:yellow_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_red_yeti_fur.json) |  |
| `eternal_starlight:red_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:red_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:gray_yeti_fur_carpet|eternal_starlight:green_yeti_fur_carpet|eternal_starlight:light_blue_yeti_fur_carpet|eternal_starlight:light_gray_yeti_fur_carpet|eternal_starlight:lime_yeti_fur_carpet|eternal_starlight:magenta_yeti_fur_carpet|eternal_starlight:orange_yeti_fur_carpet|eternal_starlight:pink_yeti_fur_carpet|eternal_starlight:purple_yeti_fur_carpet|eternal_starlight:yellow_yeti_fur_carpet|eternal_starlight:white_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_red_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:redstone_doomeden_keyhole` | PRIM | レシピ無し。ブロックredstone_doomeden_keyholeの自己ドロップ（採掘） |  |  |
| `eternal_starlight:reinforced_dusk_light` | PRIM | レシピ無し。ブロックreinforced_dusk_lightの自己ドロップ（採掘） |  |  |
| `eternal_starlight:reinforced_ice` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#c:gems/glacite + minecraft:ice は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (reinforced_ice.json) | UNRESOLVED_TAG:c:gems/glacite |
| `eternal_starlight:reinforced_ice_pane` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:reinforced_ice は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (reinforced_ice_pane.json) |  |
| `eternal_starlight:roasted_forgotten_nocturnal_millet` | AUTO | バニラ型レシピ(minecraft:campfire_cooking)の産物。入力=eternal_starlight:forgotten_nocturnal_millet は全てvanilla/PRIM/AUTOに解決 | minecraft:campfire_cooking (roasted_forgotten_nocturnal_millet_from_campfire_cooking.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:rookfish` | PRIM | レシピ無し。loot table（gameplay/fishing/fish） / mob rookfish のドロップ |  |  |
| `eternal_starlight:rookfish_air_sac` | PRIM | レシピ無し。loot table（gameplay/fishing/fish） / mob rookfish のドロップ |  |  |
| `eternal_starlight:rookfish_bucket` | SKIP | バケツ（液体/mob格納用の機能アイテム）。技術的アイテム扱い |  |  |
| `eternal_starlight:rookfish_skewer` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:cooked_rookfish + minecraft:stick + minecraft:stick + minecraft:stick は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (rookfish_skewer.json) |  |
| `eternal_starlight:rookfish_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:rotten_flesh_jerky` | PRIM | レシピ無し。loot table（gameplay/stranghoul_bartering） |  |  |
| `eternal_starlight:rotten_ham` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:sacred_lanternvine` | PRIM | レシピ無し。ブロックhanging_sacred_lanternvineのloot table / ブロックsacred_lanternvineの自己ドロップ（採掘） |  |  |
| `eternal_starlight:sacred_lanternvine_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:sacred_starlight_flower` | PRIM | レシピ無し。ブロックpotted_sacred_starlight_flowerのloot table / ブロックsacred_starlight_flowerの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:saltpeter_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:saltpeter_powder は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (saltpeter_block.json) |  |
| `eternal_starlight:saltpeter_matchbox` | GEAR | 共通タグ `c:tools/igniter` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:saltpeter_powder` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: loot table（gameplay/stranghoul_bartering） / チェスト戦利品（cursed_garden） / チェスト戦利品（golem_forge） / ブロックeternal_ice_saltpeter_oreのloot table / ブロックgrimstone_saltpeter_oreのloot table / ブロックhaze_ice_saltpeter_oreのloot table / ブロックvoidstone_saltpeter_oreのloot table |  |  |
| `eternal_starlight:scarlet_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:scarlet_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_boat.json) |  |
| `eternal_starlight:scarlet_button` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:scarlet_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (scarlet_button.json) |  |
| `eternal_starlight:scarlet_chest_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:scarlet_boat + minecraft:chest は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (scarlet_chest_boat.json) |  |
| `eternal_starlight:scarlet_door` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:scarlet_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_door.json) |  |
| `eternal_starlight:scarlet_fence` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:scarlet_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_fence.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:scarlet_fence_gate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:scarlet_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_fence_gate.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:scarlet_grass` | PRIM | レシピ無し。ブロックscarlet_grassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:scarlet_hanging_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_scarlet_log + minecraft:chain は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_hanging_sign.json) |  |
| `eternal_starlight:scarlet_leaves` | PRIM | レシピ無し。ブロックscarlet_leavesの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:leaves`=EMC1 |
| `eternal_starlight:scarlet_leaves_pile` | PRIM | レシピ無し。ブロックscarlet_leaves_pileの自己ドロップ（採掘） |  |  |
| `eternal_starlight:scarlet_log` | PRIM | レシピ無し。ブロックscarlet_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:scarlet_planks` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=#eternal_starlight:scarlet_logs は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (scarlet_planks.json) | PE既定値あり: defaults.json: タグ`minecraft:planks`=EMC8 |
| `eternal_starlight:scarlet_pressure_plate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:scarlet_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_pressure_plate.json) |  |
| `eternal_starlight:scarlet_sapling` | PRIM | レシピ無し。ブロックpotted_scarlet_saplingのloot table / ブロックscarlet_leavesのloot table / ブロックscarlet_saplingの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:saplings`=EMC32 |
| `eternal_starlight:scarlet_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:scarlet_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_sign.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:scarlet_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:scarlet_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_slab.json) |  |
| `eternal_starlight:scarlet_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:scarlet_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_stairs.json) |  |
| `eternal_starlight:scarlet_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:scarlet_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_starfire_bird_aviary.json) |  |
| `eternal_starlight:scarlet_trapdoor` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:scarlet_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_trapdoor.json) |  |
| `eternal_starlight:scarlet_wall_hanging_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:scarlet_wall_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:scarlet_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:scarlet_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (scarlet_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:sea_rosa` | PRIM | レシピ無し。ブロックsea_rosaの自己ドロップ（採掘） |  |  |
| `eternal_starlight:seeds_launcher` | GEAR | 共通タグ `c:tools/ranged_weapon` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:seeker_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:seeker_tentacle` | PRIM | レシピ無し。mob seeker のドロップ |  |  |
| `eternal_starlight:seeking_eye` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:starlight_flower + #c:ender_pearls は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (seeking_eye.json) | UNRESOLVED_TAG:c:ender_pearls |
| `eternal_starlight:shadegrieve` | PRIM | レシピ無し。ブロックshadegrieveの自己ドロップ（採掘） |  |  |
| `eternal_starlight:shadow_escargot` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:velvetumoss_ball + eternal_starlight:cooked_shadow_snail_meat + eternal_starlight:shadow_snail_shell は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (shadow_escargot.json) |  |
| `eternal_starlight:shadow_snail_meat` | PRIM | レシピ無し。mob shadow_snail のドロップ |  |  |
| `eternal_starlight:shadow_snail_pie` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:raw_amaramber + eternal_starlight:crinoa + eternal_starlight:cooked_shadow_snail_meat は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (shadow_snail_pie.json) |  |
| `eternal_starlight:shadow_snail_shell` | PRIM | レシピ無し。mob shadow_snail のドロップ |  |  |
| `eternal_starlight:shadow_snail_shell_powder` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:shadow_snail_shell は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (shadow_snail_shell_powder.json) |  |
| `eternal_starlight:shadow_snail_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:shattered_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:shattered_sword_blade` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:shimmer_lacewing_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:shining_mushroom` | PRIM | レシピ無し。ブロックpotted_shining_mushroomのloot table / ブロックshining_mushroom_blockのloot table / ブロックshining_mushroomの自己ドロップ（採掘） |  |  |
| `eternal_starlight:shining_mushroom_block` | PRIM | レシピ無し。ブロックshining_mushroom_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:shining_mushroom_stem` | PRIM | レシピ無し。ブロックshining_mushroom_stemの自己ドロップ（採掘） |  |  |
| `eternal_starlight:shivering_gel` | PRIM | レシピ無し。mob crystallized_moth のドロップ |  |  |
| `eternal_starlight:silver_pungency_fruit` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:pungency_fruit + eternal_starlight:deepsilver_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (silver_pungency_fruit.json) |  |
| `eternal_starlight:small_glowing_night_sprouts` | PRIM | レシピ無し。ブロックsmall_glowing_night_sproutsの自己ドロップ（採掘） |  |  |
| `eternal_starlight:small_night_sprouts` | PRIM | レシピ無し。ブロックsmall_night_sproutsの自己ドロップ（採掘） |  |  |
| `eternal_starlight:solar_egg` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:sonar_bomb` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:shivering_gel + #c:nuggets/deepsilver は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (sonar_bomb.json) | UNRESOLVED_TAG:c:nuggets/deepsilver |
| `eternal_starlight:soul_dew` | PRIM | レシピ無し。loot table（bosses/lunar_monstrosity） / mob tangled のドロップ |  |  |
| `eternal_starlight:soulit_spectator` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:soul_dew + eternal_starlight:nightfall_spider_eye は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (soulit_spectator.json) |  |
| `eternal_starlight:spiral_kelp` | PRIM | レシピ無し。loot table（gameplay/fishing/junk） / ブロックspiral_kelp_plantのloot table / ブロックspiral_kelpの自己ドロップ（採掘） |  |  |
| `eternal_starlight:spiral_kelp_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:springstone` | PRIM | レシピ無し。ブロックspringstoneの自己ドロップ（採掘） |  |  |
| `eternal_starlight:springstone_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:polished_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (springstone_brick_slab_from_polished_springstone_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:springstone_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:polished_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (springstone_brick_stairs_from_polished_springstone_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:springstone_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:polished_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (springstone_brick_wall_from_polished_springstone_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:springstone_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (springstone_bricks.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:springstone_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (springstone_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:springstone_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (springstone_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:springstone_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (springstone_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:spruce_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:spruce_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (spruce_starfire_bird_aviary.json) |  |
| `eternal_starlight:starcore` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: ブロックeternal_ice_starcore_oreのloot table / ブロックgrimstone_starcore_oreのloot table / ブロックhaze_ice_starcore_oreのloot table / ブロックvoidstone_starcore_oreのloot table |  |  |
| `eternal_starlight:starcore_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:starcore は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (starcore_block.json) |  |
| `eternal_starlight:starcore_light` | PRIM | レシピ無し。ブロックstarcore_lightの自己ドロップ（採掘） |  |  |
| `eternal_starlight:starfall_longbow` | GEAR | 共通タグ `c:tools/bow` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:starfire` | PRIM | レシピ無し。loot table（gameplay/starfire_bird_gift） |  |  |
| `eternal_starlight:starfire_axe` | GEAR | vanilla タグ `minecraft:axes` に所属（道具タイプ） |  |  |
| `eternal_starlight:starfire_bird_egg` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:starfire_bird_nest` | PRIM | レシピ無し。ブロックstarfire_bird_nestの自己ドロップ（採掘） |  |  |
| `eternal_starlight:starfire_bird_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:starfire_crossbow` | GEAR | 共通タグ `c:tools/crossbow` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:starfire_hammer` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:starfire_hoe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:starfire_pickaxe` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:starfire_scythe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:starfire_shovel` | GEAR | vanilla タグ `minecraft:shovels` に所属（道具タイプ） |  |  |
| `eternal_starlight:starfire_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:starfire_upgrade_smithing_template` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: チェスト戦利品（cursed_garden） / チェスト戦利品（golem_forge） |  |  |
| `eternal_starlight:starlight_flower` | PRIM | レシピ無し。ブロックpotted_starlight_flowerのloot table / ブロックstarlight_flowerの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:starlight_golem_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:starlight_golem_spawner` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:starlight_portal` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:starlight_seagrass` | PRIM | レシピ無し。ブロックstarlight_seagrassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:starlight_silver_coin` | ? | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |  |  |
| `eternal_starlight:starlight_torchflower` | PRIM | レシピ無し。ブロックpotted_starlight_torchflowerのloot table / ブロックstarlight_torchflowerの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:starlit_diamond` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: ブロックeternal_ice_starlit_diamond_oreのloot table / ブロックgrimstone_starlit_diamond_oreのloot table / ブロックhaze_ice_starlit_diamond_oreのloot table / ブロックvoidstone_starlit_diamond_oreのloot table |  |  |
| `eternal_starlight:starlit_diamond_axe` | GEAR | vanilla タグ `minecraft:axes` に所属（道具タイプ） |  |  |
| `eternal_starlight:starlit_diamond_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:starlit_diamond は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (starlit_diamond_block.json) |  |
| `eternal_starlight:starlit_diamond_boots` | GEAR | vanilla タグ `minecraft:foot_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:starlit_diamond_chestplate` | GEAR | vanilla タグ `minecraft:chest_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:starlit_diamond_helmet` | GEAR | vanilla タグ `minecraft:head_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:starlit_diamond_hoe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:starlit_diamond_leggings` | GEAR | vanilla タグ `minecraft:leg_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:starlit_diamond_pickaxe` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:starlit_diamond_shovel` | GEAR | vanilla タグ `minecraft:shovels` に所属（道具タイプ） |  |  |
| `eternal_starlight:starlit_diamond_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:starlit_lily_pad` | PRIM | レシピ無し。loot table（gameplay/fishing/junk） / ブロックstarlit_lily_padの自己ドロップ（採掘） |  |  |
| `eternal_starlight:starlit_painting` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#eternal_starlight:yeti_fur + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (starlit_painting.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:stellafly_bush` | PRIM | レシピ無し。ブロックstellafly_bushの自己ドロップ（採掘） |  |  |
| `eternal_starlight:stellagmite` | PRIM | レシピ無し。ブロックmolten_stellagmiteのloot table / ブロックstellagmiteの自己ドロップ（採掘） |  |  |
| `eternal_starlight:stellagmite_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stellagmite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (stellagmite_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:stellagmite_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stellagmite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (stellagmite_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:stellagmite_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stellagmite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (stellagmite_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:stonett` | PRIM | レシピ無し。ブロックstonettの自己ドロップ（採掘） |  |  |
| `eternal_starlight:stranghoul_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:stripped_banyin_log` | PRIM | レシピ無し。ブロックstripped_banyin_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_banyin_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_banyin_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (stripped_banyin_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_cradlewood_log` | PRIM | レシピ無し。ブロックstripped_cradlewood_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_cradlewood_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_cradlewood_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (stripped_cradlewood_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_jinglestem_log` | PRIM | レシピ無し。ブロックstripped_jinglestem_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_jinglestem_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_jinglestem_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (stripped_jinglestem_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_lunar_log` | PRIM | レシピ無し。ブロックstripped_lunar_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_lunar_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_lunar_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (stripped_lunar_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_northland_log` | PRIM | レシピ無し。ブロックstripped_northland_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_northland_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_northland_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (stripped_northland_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_scarlet_log` | PRIM | レシピ無し。ブロックstripped_scarlet_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_scarlet_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_scarlet_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (stripped_scarlet_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_torreya_log` | PRIM | レシピ無し。ブロックstripped_torreya_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:stripped_torreya_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_torreya_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (stripped_torreya_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:sunset_thornbloom` | PRIM | レシピ無し。ブロックpotted_sunset_thornbloomのloot table / ブロックsunset_thornbloomの自己ドロップ（採掘） |  |  |
| `eternal_starlight:suspicious_dimslag` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:suspicious_dusted_gravel` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:swamp_rose` | PRIM | レシピ無し。ブロックpotted_swamp_roseのloot table / ブロックswamp_roseの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:tall_crescent_grass` | PRIM | レシピ無し。ブロックtall_crescent_grassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:tall_gladespike` | PRIM | レシピ無し。ブロックtall_gladespikeの自己ドロップ（採掘） |  |  |
| `eternal_starlight:tall_glowing_crescent_grass` | PRIM | レシピ無し。ブロックtall_glowing_crescent_grassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:tall_golden_grass` | PRIM | レシピ無し。ブロックtall_golden_grassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:tangled_skull` | PRIM | レシピ無し。loot table（bosses/lunar_monstrosity） / mob tangled_skull のドロップ / ブロックtangled_skullの自己ドロップ（採掘） / ブロックtangled_wall_skullのloot table |  |  |
| `eternal_starlight:tangled_skull_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:tangled_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:tangled_wall_skull` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:tear_bomb` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:pungency_fruit + #c:gunpowders + #c:gems/malarite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (tear_bomb.json) | UNRESOLVED_TAG:c:gems/malarite; UNRESOLVED_TAG:c:gunpowders |
| `eternal_starlight:tear_bomb_minecart` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:tear_bomb + minecraft:minecart は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (tear_bomb_minecart.json) |  |
| `eternal_starlight:tenacious_nightfall_grass_block` | PRIM | レシピ無し。ブロックtenacious_nightfall_grass_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:tenacious_petal` | PRIM | レシピ無し。loot table（bosses/lunar_monstrosity） |  |  |
| `eternal_starlight:tenacious_vine` | PRIM | レシピ無し。loot table（bosses/lunar_monstrosity） |  |  |
| `eternal_starlight:tentacle_spike` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:seeker_tentacle + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (tentacle_spike.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:tentacles_coral` | PRIM | レシピ無し。ブロックtentacles_coralの自己ドロップ（採掘） |  |  |
| `eternal_starlight:tentacles_coral_block` | PRIM | レシピ無し。ブロックtentacles_coral_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:tentacles_coral_fan` | PRIM | レシピ無し。ブロックtentacles_coral_fanの自己ドロップ（採掘） |  |  |
| `eternal_starlight:tentacles_coral_wall_fan` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:the_gatekeeper_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:the_gatekeeper_spawner` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:thermabyssal_geyser` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:thermabyssal_magma_block` | PRIM | レシピ無し。ブロックthermabyssal_magma_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:thermabysslate` | PRIM | レシピ無し。ブロックthermabyssal_geyserのloot table / ブロックthermabysslateの自己ドロップ（採掘） |  |  |
| `eternal_starlight:thermal_springstone` | PRIM | レシピ無し。ブロックthermal_springstoneの自己ドロップ（採掘） |  | PE強制0: c:ores |
| `eternal_starlight:thermal_springstone_axe` | GEAR | vanilla タグ `minecraft:axes` に所属（道具タイプ） |  |  |
| `eternal_starlight:thermal_springstone_boots` | GEAR | vanilla タグ `minecraft:foot_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:thermal_springstone_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:thermal_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (thermal_springstone_brick_slab_from_thermal_springstone_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:thermal_springstone_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:thermal_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (thermal_springstone_brick_stairs_from_thermal_springstone_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:thermal_springstone_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:thermal_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (thermal_springstone_brick_wall_from_thermal_springstone_stonecutting.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:thermal_springstone_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:thermal_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (thermal_springstone_bricks.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:thermal_springstone_chestplate` | GEAR | vanilla タグ `minecraft:chest_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:thermal_springstone_hammer` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:thermal_springstone_helmet` | GEAR | vanilla タグ `minecraft:head_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:thermal_springstone_hoe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:thermal_springstone_ingot` | AUTO | バニラ型レシピ(minecraft:blasting)の産物。入力=eternal_starlight:thermal_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:blasting (thermal_springstone_ingot_blasting_from_thermal_springstone.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:thermal_springstone_leggings` | GEAR | vanilla タグ `minecraft:leg_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:thermal_springstone_pickaxe` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:thermal_springstone_scythe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:thermal_springstone_shovel` | GEAR | vanilla タグ `minecraft:shovels` に所属（道具タイプ） |  |  |
| `eternal_starlight:thermal_springstone_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:thermal_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (thermal_springstone_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:thermal_springstone_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:thermal_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (thermal_springstone_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:thermal_springstone_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:thermal_springstone_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:thermal_springstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (thermal_springstone_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:thin_eternal_ice` | PRIM | レシピ無し。ブロックthin_eternal_iceの自己ドロップ（採掘） |  |  |
| `eternal_starlight:thioquartz_arrow` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#eternal_starlight:arrow_feathers + #c:rods/wooden + #c:gems/thioquartz は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (thioquartz_arrow.json) | UNRESOLVED_TAG:c:gems/thioquartz; UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:thioquartz_block` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:thioquartz_shard は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (thioquartz_block.json) |  |
| `eternal_starlight:thioquartz_cluster` | PRIM | レシピ無し。ブロックthioquartz_clusterの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`c:gems/quartz`=EMC256 |
| `eternal_starlight:thioquartz_shard` | PRIM | レシピ無し。loot table（gameplay/stranghoul_bartering） / ブロックthioquartz_clusterのloot table |  |  |
| `eternal_starlight:thirst_walker_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:tiny_creteor_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:tooth_of_hunger` | PRIM | レシピ無し。mob thirst_walker のドロップ |  |  |
| `eternal_starlight:tooth_of_hunger_tile_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:tooth_of_hunger_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (tooth_of_hunger_tile_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:tooth_of_hunger_tile_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:tooth_of_hunger_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (tooth_of_hunger_tile_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:tooth_of_hunger_tile_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:tooth_of_hunger_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (tooth_of_hunger_tile_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:tooth_of_hunger_tiles` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:tooth_of_hunger は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (tooth_of_hunger_tiles.json) |  |
| `eternal_starlight:torreya_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_boat.json) |  |
| `eternal_starlight:torreya_button` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:torreya_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (torreya_button.json) |  |
| `eternal_starlight:torreya_campfire` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#c:raw_materials/amaramber + #eternal_starlight:torreya_logs + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_campfire.json) | UNRESOLVED_TAG:c:raw_materials/amaramber; UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:torreya_chest_boat` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:torreya_boat + minecraft:chest は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (torreya_chest_boat.json) |  |
| `eternal_starlight:torreya_door` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_door.json) |  |
| `eternal_starlight:torreya_fence` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_fence.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:torreya_fence_gate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_fence_gate.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:torreya_hanging_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:stripped_torreya_log + minecraft:chain は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_hanging_sign.json) |  |
| `eternal_starlight:torreya_leaves` | PRIM | レシピ無し。ブロックtorreya_leavesの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:leaves`=EMC1 |
| `eternal_starlight:torreya_log` | PRIM | レシピ無し。ブロックtorreya_logの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:torreya_planks` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=#eternal_starlight:torreya_logs は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (torreya_planks.json) | PE既定値あり: defaults.json: タグ`minecraft:planks`=EMC8 |
| `eternal_starlight:torreya_pressure_plate` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_pressure_plate.json) |  |
| `eternal_starlight:torreya_sapling` | PRIM | レシピ無し。ブロックpotted_torreya_saplingのloot table / ブロックtorreya_leavesのloot table / ブロックtorreya_saplingの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:saplings`=EMC32 |
| `eternal_starlight:torreya_sign` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_planks + #c:rods/wooden は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_sign.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:torreya_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_slab.json) |  |
| `eternal_starlight:torreya_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_stairs.json) |  |
| `eternal_starlight:torreya_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_starfire_bird_aviary.json) |  |
| `eternal_starlight:torreya_tile_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_tile_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:torreya_tile_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_tile_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:torreya_tile_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_tiles は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_tile_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:torreya_tiles` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#c:ingots/amaramber + #eternal_starlight:torreya_logs は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_tiles.json) | UNRESOLVED_TAG:c:ingots/amaramber |
| `eternal_starlight:torreya_trapdoor` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_planks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_trapdoor.json) |  |
| `eternal_starlight:torreya_vines` | PRIM | レシピ無し。ブロックtorreya_vines_plantのloot table / ブロックtorreya_vinesの自己ドロップ（採掘） |  |  |
| `eternal_starlight:torreya_vines_plant` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:torreya_wall_hanging_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:torreya_wall_sign` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:torreya_wood` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:torreya_log は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (torreya_wood.json) | PE既定値あり: defaults.json: タグ`minecraft:logs`=EMC32 |
| `eternal_starlight:toxite` | PRIM | レシピ無し。ブロックtoxiteの自己ドロップ（採掘） |  |  |
| `eternal_starlight:toxite_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:polished_toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (toxite_brick_slab_from_polished_toxite_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:toxite_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:polished_toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (toxite_brick_stairs_from_polished_toxite_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:toxite_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:polished_toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (toxite_brick_wall_from_polished_toxite_stonecutting.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:toxite_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (toxite_bricks.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:toxite_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (toxite_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:toxite_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (toxite_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:toxite_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:toxite は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (toxite_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:twilight_gaze_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:twilight_sand` | PRIM | レシピ無し。ブロックtwilight_sandの自己ドロップ（採掘） |  |  |
| `eternal_starlight:twilight_sandstone` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:twilight_sand は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (twilight_sandstone.json) |  |
| `eternal_starlight:twilight_sandstone_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:twilight_sandstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (twilight_sandstone_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:twilight_sandstone_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:twilight_sandstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (twilight_sandstone_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:twilight_sandstone_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:twilight_sandstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (twilight_sandstone_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:twilvewyrm_herb` | PRIM | レシピ無し。ブロックtwilvewyrm_herbの自己ドロップ（採掘） |  |  |
| `eternal_starlight:twining_armor_trim_smithing_template` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: loot table（bosses/lunar_monstrosity） |  |  |
| `eternal_starlight:underminer` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:unrealium_axe` | GEAR | vanilla タグ `minecraft:axes` に所属（道具タイプ） |  |  |
| `eternal_starlight:unrealium_bars` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:unrealium_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (unrealium_bars.json) |  |
| `eternal_starlight:unrealium_block` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: ブロックunrealium_blockの自己ドロップ（採掘） |  |  |
| `eternal_starlight:unrealium_boots` | GEAR | vanilla タグ `minecraft:foot_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:unrealium_chestplate` | GEAR | vanilla タグ `minecraft:chest_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:unrealium_crossbow` | GEAR | 共通タグ `c:tools/crossbow` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:unrealium_helmet` | GEAR | vanilla タグ `minecraft:head_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:unrealium_hoe` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:unrealium_ingot` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:unrealium_block は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (unrealium_ingot_from_unrealium_block.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:unrealium_leggings` | GEAR | vanilla タグ `minecraft:leg_armor` に所属（防具タイプ） |  |  |
| `eternal_starlight:unrealium_nugget` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:unrealium_ingot は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (unrealium_nugget.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:unrealium_pickaxe` | GEAR | vanilla タグ `minecraft:pickaxes` に所属（道具タイプ） |  |  |
| `eternal_starlight:unrealium_shovel` | GEAR | vanilla タグ `minecraft:shovels` に所属（道具タイプ） |  |  |
| `eternal_starlight:unrealium_sickle` | GEAR | vanilla タグ `minecraft:hoes` に所属（道具タイプ） |  |  |
| `eternal_starlight:unrealium_sword` | GEAR | vanilla タグ `minecraft:swords` に所属（道具タイプ） |  |  |
| `eternal_starlight:velvetumoss` | PRIM | レシピ無し。ブロックvelvetumossの自己ドロップ（採掘） |  |  |
| `eternal_starlight:velvetumoss_ball` | PRIM | レシピ無し。ブロックvelvetumossのloot table |  |  |
| `eternal_starlight:velvetumoss_villi` | PRIM | レシピ無し。ブロックvelvetumoss_villiの自己ドロップ（採掘） |  |  |
| `eternal_starlight:vividstalk` | PRIM | レシピ無し。ブロックpotted_vividstalkのloot table / ブロックvividstalkの自己ドロップ（採掘） |  |  |
| `eternal_starlight:voidstone` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:voidstone_spike は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (voidstone.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:voidstone_brick_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (voidstone_brick_slab_from_cobbled_voidstone_stonecutting.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:voidstone_brick_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (voidstone_brick_stairs_from_cobbled_voidstone_stonecutting.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:voidstone_brick_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (voidstone_brick_wall_from_cobbled_voidstone_stonecutting.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:voidstone_bricks` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:polished_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (voidstone_bricks.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:voidstone_deepsilver_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:voidstone_malarite_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:malarite）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:voidstone_redstone_ore` | VANILLA_DROP | バニラアイテムをドロップする鉱石ブロック（minecraft:redstone）。ProjectE本体が既に値を持つ領域のためスコープ外 |  |  |
| `eternal_starlight:voidstone_saltpeter_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:saltpeter_powder）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:voidstone_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (voidstone_slab.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:voidstone_spike` | PRIM | レシピ無し。ブロックvoidstone_spikeの自己ドロップ（採掘） |  |  |
| `eternal_starlight:voidstone_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (voidstone_stairs.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:voidstone_starcore_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starcore）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:voidstone_starlit_diamond_ore` | ORE_BLOCK | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starlit_diamond）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |  | PE強制0: c:ores |
| `eternal_starlight:voidstone_tile_slab` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (voidstone_tile_slab_from_cobbled_voidstone_stonecutting.json) | レシピは他に5件存在（全6件） |
| `eternal_starlight:voidstone_tile_stairs` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (voidstone_tile_stairs_from_cobbled_voidstone_stonecutting.json) | レシピは他に5件存在（全6件） |
| `eternal_starlight:voidstone_tile_wall` | AUTO | バニラ型レシピ(minecraft:stonecutting)の産物。入力=eternal_starlight:cobbled_voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:stonecutting (voidstone_tile_wall_from_cobbled_voidstone_stonecutting.json) | レシピは他に5件存在（全6件） |
| `eternal_starlight:voidstone_tiles` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:voidstone_bricks は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (voidstone_tiles.json) | レシピは他に4件存在（全5件） |
| `eternal_starlight:voidstone_wall` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=eternal_starlight:voidstone は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (voidstone_wall.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:voracious_arrow` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=#eternal_starlight:arrow_feathers + #c:rods/wooden + eternal_starlight:tooth_of_hunger は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (voracious_arrow.json) | UNRESOLVED_TAG:c:rods/wooden |
| `eternal_starlight:wall_doomed_redstone_torch` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:wall_doomed_torch` | SKIP | item companion が無い（レシピ・loot table・item lang キーのいずれにもid として一度も出てこない）。壁設置/鉢植え/柄付き実/液体/ポータル等の非設置バリアントで、それ自体をItemStackとして入手する手段が無い |  |  |
| `eternal_starlight:wand_of_teleportation` | PRIM | レシピ無し。loot table（bosses/lunar_monstrosity） |  |  |
| `eternal_starlight:warhammer_pendant` | PRIM | レシピ無し。チェスト戦利品（accessories） |  |  |
| `eternal_starlight:warped_starfire_bird_aviary` | AUTO | バニラ型レシピ(minecraft:crafting_shaped)の産物。入力=minecraft:warped_planks + eternal_starlight:starfire は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shaped (warped_starfire_bird_aviary.json) |  |
| `eternal_starlight:waxed_alloy_furnace` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:alloy_furnace + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_alloy_furnace.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:waxed_chiseled_golem_steel_block` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:chiseled_golem_steel_block + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_chiseled_golem_steel_block.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:waxed_golem_steel_bars` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:golem_steel_bars + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_golem_steel_bars.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:waxed_golem_steel_block` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:golem_steel_block + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_golem_steel_block.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:waxed_golem_steel_grate` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:golem_steel_grate + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_golem_steel_grate.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:waxed_golem_steel_jet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:golem_steel_jet + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_golem_steel_jet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:waxed_golem_steel_pillar` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:golem_steel_pillar + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_golem_steel_pillar.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:waxed_golem_steel_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:golem_steel_slab + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_golem_steel_slab.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:waxed_golem_steel_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:golem_steel_stairs + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_golem_steel_stairs.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:waxed_golem_steel_tile_slab` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:golem_steel_tile_slab + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_golem_steel_tile_slab.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:waxed_golem_steel_tile_stairs` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:golem_steel_tile_stairs + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_golem_steel_tile_stairs.json) | レシピは他に3件存在（全4件） |
| `eternal_starlight:waxed_golem_steel_tiles` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=eternal_starlight:golem_steel_tiles + minecraft:honeycomb は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (waxed_golem_steel_tiles.json) | レシピは他に2件存在（全3件） |
| `eternal_starlight:whisperbloom` | PRIM | レシピ無し。ブロックpotted_whisperbloomのloot table / ブロックwhisperbloomの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:white_yeti_fur` | PRIM | 循環参照レシピのため解決不能。world evidence で判定: mob yeti のドロップ / ブロックwhite_yeti_furの自己ドロップ（採掘） |  |  |
| `eternal_starlight:white_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:white_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:gray_yeti_fur_carpet|eternal_starlight:green_yeti_fur_carpet|eternal_starlight:light_blue_yeti_fur_carpet|eternal_starlight:light_gray_yeti_fur_carpet|eternal_starlight:lime_yeti_fur_carpet|eternal_starlight:magenta_yeti_fur_carpet|eternal_starlight:orange_yeti_fur_carpet|eternal_starlight:pink_yeti_fur_carpet|eternal_starlight:purple_yeti_fur_carpet|eternal_starlight:red_yeti_fur_carpet|eternal_starlight:yellow_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_white_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:wick_grass` | PRIM | レシピ無し。ブロックwick_grassの自己ドロップ（採掘） |  |  |
| `eternal_starlight:wilted_crossbow` | GEAR | 共通タグ `c:tools/crossbow` に所属（道具/防具ワイルドカード） |  |  |
| `eternal_starlight:withered_desert_amethysia` | PRIM | レシピ無し。ブロックpotted_withered_desert_amethysiaのloot table / ブロックwithered_desert_amethysiaの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:withered_starlight_flower` | PRIM | レシピ無し。ブロックpotted_withered_starlight_flowerのloot table / ブロックwithered_starlight_flowerの自己ドロップ（採掘） |  | PE既定値あり: defaults.json: タグ`minecraft:small_flowers`=EMC16 |
| `eternal_starlight:yellow_yeti_fur` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:yellow_dye + eternal_starlight:black_yeti_fur|eternal_starlight:blue_yeti_fur|eternal_starlight:brown_yeti_fur|eternal_starlight:cyan_yeti_fur|eternal_starlight:gray_yeti_fur|eternal_starlight:green_yeti_fur|eternal_starlight:light_blue_yeti_fur|eternal_starlight:light_gray_yeti_fur|eternal_starlight:lime_yeti_fur|eternal_starlight:magenta_yeti_fur|eternal_starlight:orange_yeti_fur|eternal_starlight:pink_yeti_fur|eternal_starlight:purple_yeti_fur|eternal_starlight:red_yeti_fur|eternal_starlight:white_yeti_fur は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_yellow_yeti_fur.json) |  |
| `eternal_starlight:yellow_yeti_fur_carpet` | AUTO | バニラ型レシピ(minecraft:crafting_shapeless)の産物。入力=minecraft:yellow_dye + eternal_starlight:black_yeti_fur_carpet|eternal_starlight:blue_yeti_fur_carpet|eternal_starlight:brown_yeti_fur_carpet|eternal_starlight:cyan_yeti_fur_carpet|eternal_starlight:gray_yeti_fur_carpet|eternal_starlight:green_yeti_fur_carpet|eternal_starlight:light_blue_yeti_fur_carpet|eternal_starlight:light_gray_yeti_fur_carpet|eternal_starlight:lime_yeti_fur_carpet|eternal_starlight:magenta_yeti_fur_carpet|eternal_starlight:orange_yeti_fur_carpet|eternal_starlight:pink_yeti_fur_carpet|eternal_starlight:purple_yeti_fur_carpet|eternal_starlight:red_yeti_fur_carpet|eternal_starlight:white_yeti_fur_carpet は全てvanilla/PRIM/AUTOに解決 | minecraft:crafting_shapeless (dye_yellow_yeti_fur_carpet.json) | レシピは他に1件存在（全2件） |
| `eternal_starlight:yeti_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |
| `eternal_starlight:zombified_ratlin_spawn_egg` | SKIP | スポーン卵。技術的アイテム、サバイバル入手不可 |  |  |

## PRIM の節

| id | 根拠 |
|---|---|
| `eternal_starlight:abyssal_fruit` | レシピ無し。loot table（gameplay/fishing/junk） / ブロックabyssal_kelp_plantのloot table / ブロックabyssal_kelpのloot table |
| `eternal_starlight:abyssal_magma_block` | レシピ無し。ブロックabyssal_magma_blockの自己ドロップ（採掘） |
| `eternal_starlight:abysslate` | レシピ無し。ブロックabyssal_geyserのloot table / ブロックabysslateの自己ドロップ（採掘） |
| `eternal_starlight:algaleaves` | レシピ無し。ブロックalgaleavesの自己ドロップ（採掘） |
| `eternal_starlight:alloy_furnace` | レシピ無し。ブロックalloy_furnaceの自己ドロップ（採掘） |
| `eternal_starlight:amaramber_grass` | レシピ無し。ブロックamaramber_grassの自己ドロップ（採掘） / ブロックpotted_amaramber_grassのloot table |
| `eternal_starlight:amaramber_grass_bush` | レシピ無し。ブロックamaramber_grass_bushの自己ドロップ（採掘） |
| `eternal_starlight:amethysia_grass` | レシピ無し。ブロックamethysia_grassの自己ドロップ（採掘） |
| `eternal_starlight:ashen_snow` | レシピ無し。ブロックashen_snowの自己ドロップ（採掘） |
| `eternal_starlight:ashen_snowball` | レシピ無し。ブロックashen_snowのloot table |
| `eternal_starlight:aureate_flower` | レシピ無し。ブロックaureate_flowerの自己ドロップ（採掘） / ブロックpotted_aureate_flowerのloot table |
| `eternal_starlight:aurora_deer_steak` | レシピ無し。mob aurora_deer のドロップ |
| `eternal_starlight:banyin_leaves` | レシピ無し。ブロックbanyin_leavesの自己ドロップ（採掘） |
| `eternal_starlight:banyin_log` | レシピ無し。ブロックbanyin_logの自己ドロップ（採掘） |
| `eternal_starlight:banyin_roots` | レシピ無し。ブロックbanyin_rootsの自己ドロップ（採掘） |
| `eternal_starlight:banyin_sapling` | レシピ無し。ブロックbanyin_leavesのloot table / ブロックbanyin_saplingの自己ドロップ（採掘） / ブロックpotted_banyin_saplingのloot table |
| `eternal_starlight:battleaxe_pendant` | レシピ無し。loot table（gameplay/stranghoul_bartering） |
| `eternal_starlight:blazebank_grass` | レシピ無し。ブロックblazebank_grassの自己ドロップ（採掘） |
| `eternal_starlight:blazing_starcore_block` | レシピ無し。ブロックblazing_starcore_blockの自己ドロップ（採掘） |
| `eternal_starlight:blooming_blue_starlight_crystal_cluster` | レシピ無し。ブロックblooming_blue_starlight_crystal_clusterの自己ドロップ（採掘） |
| `eternal_starlight:blooming_red_starlight_crystal_cluster` | レシピ無し。ブロックblooming_red_starlight_crystal_clusterの自己ドロップ（採掘） |
| `eternal_starlight:blooming_shadegrieve` | レシピ無し。ブロックblooming_shadegrieveの自己ドロップ（採掘） |
| `eternal_starlight:blue_crystal_moss_block` | レシピ無し。ブロックblue_crystal_moss_blockの自己ドロップ（採掘） |
| `eternal_starlight:blue_crystal_roots` | レシピ無し。ブロックblue_crystal_rootsの自己ドロップ（採掘） |
| `eternal_starlight:blue_crystalfleur` | レシピ無し。ブロックblue_crystalfleurの自己ドロップ（採掘） / ブロックpotted_blue_crystalfleurのloot table |
| `eternal_starlight:blue_crystalfleur_vine` | レシピ無し。ブロックblue_crystalfleur_vineの自己ドロップ（採掘） |
| `eternal_starlight:blue_crystallized_lunar_log` | レシピ無し。ブロックblue_crystallized_lunar_logの自己ドロップ（採掘） |
| `eternal_starlight:blue_starlight_crystal_block` | レシピ無し。ブロックblue_starlight_crystal_blockの自己ドロップ（採掘） |
| `eternal_starlight:blue_starlight_crystal_cluster` | レシピ無し。ブロックblue_starlight_crystal_clusterの自己ドロップ（採掘） |
| `eternal_starlight:blue_starlight_crystal_shard` | レシピ無し。mob crystallized_moth のドロップ / ブロックblooming_blue_starlight_crystal_clusterのloot table / ブロックblue_starlight_crystal_clusterのloot table |
| `eternal_starlight:book` | レシピ無し。loot table（bosses/the_gatekeeper） |
| `eternal_starlight:bouldershroom` | レシピ無し。ブロックbouldershroom_blockのloot table / ブロックbouldershroomの自己ドロップ（採掘） / ブロックpotted_bouldershroomのloot table |
| `eternal_starlight:bouldershroom_block` | レシピ無し。ブロックbouldershroom_blockの自己ドロップ（採掘） |
| `eternal_starlight:bouldershroom_stem` | レシピ無し。ブロックbouldershroom_stemの自己ドロップ（採掘） |
| `eternal_starlight:carved_lunaris_cactus_fruit` | レシピ無し。ブロックcarved_lunaris_cactus_fruitの自己ドロップ（採掘） |
| `eternal_starlight:cave_moss` | レシピ無し。mob ratlin のドロップ / ブロックcave_moss_plantのloot table / ブロックcave_moss_veinのloot table / ブロックcave_mossの自己ドロップ（採掘） |
| `eternal_starlight:cave_moss_block` | レシピ無し。ブロックcave_moss_blockの自己ドロップ（採掘） |
| `eternal_starlight:circulush` | レシピ無し。ブロックcirculushの自己ドロップ（採掘） |
| `eternal_starlight:cobbled_grimstone` | レシピ無し。mob grimstone_golem のドロップ / ブロックcobbled_grimstoneの自己ドロップ（採掘） / ブロックgrimstoneのloot table |
| `eternal_starlight:cobbled_radianite` | レシピ無し。ブロックcobbled_radianiteの自己ドロップ（採掘） / ブロックradianiteのloot table |
| `eternal_starlight:cobbled_voidstone` | レシピ無し。ブロックcobbled_voidstoneの自己ドロップ（採掘） / ブロックvoidstoneのloot table |
| `eternal_starlight:coldsnap` | レシピ無し。loot table（bosses/permafrost） |
| `eternal_starlight:conebloom` | レシピ無し。ブロックconebloomの自己ドロップ（採掘） / ブロックpotted_conebloomのloot table |
| `eternal_starlight:cradlewood_leaves` | レシピ無し。ブロックcradlewood_leavesの自己ドロップ（採掘） |
| `eternal_starlight:cradlewood_log` | レシピ無し。ブロックcradlewood_logの自己ドロップ（採掘） |
| `eternal_starlight:cradlewood_sapling` | レシピ無し。ブロックcradlewood_leavesのloot table / ブロックcradlewood_saplingの自己ドロップ（採掘） / ブロックpotted_cradlewood_saplingのloot table |
| `eternal_starlight:crescent_grass` | レシピ無し。ブロックcrescent_grassの自己ドロップ（採掘） / ブロックpotted_crescent_grassのloot table |
| `eternal_starlight:crescent_pendant` | レシピ無し。loot table（bosses/lunar_monstrosity） |
| `eternal_starlight:crescentleaf` | レシピ無し。ブロックcrescentleafの自己ドロップ（採掘） |
| `eternal_starlight:creteor_hide` | レシピ無し。mob creteor のドロップ / mob tiny_creteor のドロップ |
| `eternal_starlight:crinoa` | 循環参照レシピのため解決不能。world evidence で判定: ブロックcrinoaの自己ドロップ（採掘） |
| `eternal_starlight:crinoa_seeds` | レシピ無し。ブロックamethysia_grassのloot table / ブロックcrinoaのloot table |
| `eternal_starlight:cryobyssal_magma_block` | レシピ無し。ブロックcryobyssal_magma_blockの自己ドロップ（採掘） |
| `eternal_starlight:cryobysslate` | レシピ無し。ブロックcryobyssal_geyserのloot table / ブロックcryobysslateの自己ドロップ（採掘） |
| `eternal_starlight:crystallized_lunar_grass` | レシピ無し。ブロックcrystallized_lunar_grassの自己ドロップ（採掘） |
| `eternal_starlight:crystallized_sand` | レシピ無し。ブロックcrystallized_sandの自己ドロップ（採掘） |
| `eternal_starlight:crystallum_coral` | レシピ無し。ブロックcrystallum_coralの自己ドロップ（採掘） |
| `eternal_starlight:crystallum_coral_block` | レシピ無し。ブロックcrystallum_coral_blockの自己ドロップ（採掘） |
| `eternal_starlight:crystallum_coral_fan` | レシピ無し。ブロックcrystallum_coral_fanの自己ドロップ（採掘） |
| `eternal_starlight:cyan_lunar_leaves` | レシピ無し。ブロックcyan_lunar_leavesの自己ドロップ（採掘） |
| `eternal_starlight:dead_crystallum_coral` | レシピ無し。ブロックdead_crystallum_coralの自己ドロップ（採掘） |
| `eternal_starlight:dead_crystallum_coral_block` | レシピ無し。ブロックcrystallum_coral_blockのloot table / ブロックdead_crystallum_coral_blockの自己ドロップ（採掘） |
| `eternal_starlight:dead_crystallum_coral_fan` | レシピ無し。ブロックdead_crystallum_coral_fanの自己ドロップ（採掘） |
| `eternal_starlight:dead_golden_coral` | レシピ無し。ブロックdead_golden_coralの自己ドロップ（採掘） |
| `eternal_starlight:dead_golden_coral_block` | レシピ無し。ブロックdead_golden_coral_blockの自己ドロップ（採掘） / ブロックgolden_coral_blockのloot table |
| `eternal_starlight:dead_golden_coral_fan` | レシピ無し。ブロックdead_golden_coral_fanの自己ドロップ（採掘） |
| `eternal_starlight:dead_lunar_bush` | レシピ無し。ブロックdead_lunar_bushの自己ドロップ（採掘） / ブロックpotted_dead_lunar_bushのloot table |
| `eternal_starlight:dead_lunar_log` | レシピ無し。ブロックdead_lunar_logの自己ドロップ（採掘） |
| `eternal_starlight:dead_tentacles_coral` | レシピ無し。ブロックdead_tentacles_coralの自己ドロップ（採掘） |
| `eternal_starlight:dead_tentacles_coral_block` | レシピ無し。ブロックdead_tentacles_coral_blockの自己ドロップ（採掘） / ブロックtentacles_coral_blockのloot table |
| `eternal_starlight:dead_tentacles_coral_fan` | レシピ無し。ブロックdead_tentacles_coral_fanの自己ドロップ（採掘） |
| `eternal_starlight:desert_amethysia` | レシピ無し。ブロックdesert_amethysiaの自己ドロップ（採掘） / ブロックpotted_desert_amethysiaのloot table |
| `eternal_starlight:dimslag` | レシピ無し。ブロックdimslagの自己ドロップ（採掘） |
| `eternal_starlight:doomed_redstone_torch` | レシピ無し。ブロックdoomed_redstone_torchの自己ドロップ（採掘） / ブロックwall_doomed_redstone_torchのloot table |
| `eternal_starlight:doomed_torch` | レシピ無し。ブロックdoomed_torchの自己ドロップ（採掘） / ブロックwall_doomed_torchのloot table |
| `eternal_starlight:doomeden_bricks` | レシピ無し。ブロックdoomeden_bricksの自己ドロップ（採掘） |
| `eternal_starlight:doomeden_keyhole` | レシピ無し。ブロックdoomeden_keyholeの自己ドロップ（採掘） |
| `eternal_starlight:doomeden_light` | レシピ無し。ブロックdoomeden_lightの自己ドロップ（採掘） |
| `eternal_starlight:drying_rack` | レシピ無し。loot table（gameplay/stranghoul_bartering） / ブロックdrying_rackの自己ドロップ（採掘） |
| `eternal_starlight:dusk_emitter` | レシピ無し。ブロックdusk_emitterの自己ドロップ（採掘） |
| `eternal_starlight:dusk_glass` | レシピ無し。ブロックdusk_glassの自己ドロップ（採掘） |
| `eternal_starlight:dusk_light` | レシピ無し。ブロックdusk_lightの自己ドロップ（採掘） |
| `eternal_starlight:dusted_gravel` | レシピ無し。ブロックdusted_gravelの自己ドロップ（採掘） / ブロックglowing_mossy_dusted_gravelのloot table / ブロックmossy_dusted_gravelのloot table |
| `eternal_starlight:dusted_shard` | レシピ無し。ブロックdusted_gravelのloot table / ブロックglowing_mossy_dusted_gravelのloot table / ブロックmossy_dusted_gravelのloot table |
| `eternal_starlight:eternal_ice` | レシピ無し。ブロックeternal_iceの自己ドロップ（採掘） |
| `eternal_starlight:fantabud` | レシピ無し。ブロックfantabudの自己ドロップ（採掘） |
| `eternal_starlight:fantafern` | レシピ無し。ブロックfantafernの自己ドロップ（採掘） / ブロックpotted_fantafernのloot table |
| `eternal_starlight:fantagrass` | レシピ無し。ブロックfantagrassの自己ドロップ（採掘） |
| `eternal_starlight:fantasy_grass_block` | レシピ無し。ブロックfantasy_grass_blockの自己ドロップ（採掘） |
| `eternal_starlight:fantasy_grass_carpet` | レシピ無し。ブロックfantasy_grass_carpetの自己ドロップ（採掘） |
| `eternal_starlight:fire_orchid` | レシピ無し。ブロックfire_orchidの自己ドロップ（採掘） / ブロックpotted_fire_orchidのloot table |
| `eternal_starlight:flowglaze_upgrade_smithing_template` | 循環参照レシピのため解決不能。world evidence で判定: チェスト戦利品（cursed_garden） / チェスト戦利品（golem_forge） |
| `eternal_starlight:forge_armor_trim_smithing_template` | 循環参照レシピのため解決不能。world evidence で判定: loot table（bosses/starlight_golem） |
| `eternal_starlight:forgotten_nocturnal_millet` | レシピ無し。ブロックnocturnal_millet_panicleのloot table |
| `eternal_starlight:frozen_tube` | レシピ無し。loot table（bosses/permafrost） / mob freeze のドロップ / チェスト戦利品（golem_forge） |
| `eternal_starlight:fungus_amulet` | レシピ無し。チェスト戦利品（accessories） |
| `eternal_starlight:glacite` | レシピ無し。ブロックglaciteの自己ドロップ（採掘） |
| `eternal_starlight:gladespike` | レシピ無し。ブロックgladespikeの自己ドロップ（採掘） / ブロックpotted_gladespikeのloot table |
| `eternal_starlight:gleech_egg` | レシピ無し。mob gleech のドロップ |
| `eternal_starlight:glimmerfly_bush` | レシピ無し。ブロックglimmerfly_bushの自己ドロップ（採掘） |
| `eternal_starlight:glintgrass` | レシピ無し。ブロックglintgrassの自己ドロップ（採掘） |
| `eternal_starlight:gloomcandle_root` | レシピ無し。ブロックgloomcandle_rootの自己ドロップ（採掘） |
| `eternal_starlight:gloreed` | レシピ無し。ブロックgloreedの自己ドロップ（採掘） |
| `eternal_starlight:glowing_crescent_grass` | レシピ無し。チェスト戦利品（cursed_garden） / ブロックglowing_crescent_grassの自己ドロップ（採掘） / ブロックpotted_glowing_crescent_grassのloot table |
| `eternal_starlight:glowing_grimstone` | レシピ無し。ブロックglowing_grimstoneの自己ドロップ（採掘） |
| `eternal_starlight:glowing_lunar_bush` | レシピ無し。ブロックglowing_lunar_bushの自己ドロップ（採掘） |
| `eternal_starlight:glowing_lunar_grass` | レシピ無し。チェスト戦利品（cursed_garden） / ブロックglowing_lunar_grassの自己ドロップ（採掘） |
| `eternal_starlight:glowing_mossy_dusted_gravel` | レシピ無し。ブロックglowing_mossy_dusted_gravelの自己ドロップ（採掘） |
| `eternal_starlight:glowing_mushroom` | レシピ無し。ブロックglowing_mushroom_blockのloot table / ブロックglowing_mushroomの自己ドロップ（採掘） / ブロックpotted_glowing_mushroomのloot table |
| `eternal_starlight:glowing_mushroom_block` | レシピ無し。ブロックglowing_mushroom_blockの自己ドロップ（採掘） |
| `eternal_starlight:glowing_mushroom_stem` | レシピ無し。ブロックglowing_mushroom_stemの自己ドロップ（採掘） |
| `eternal_starlight:glowing_night_sprouts` | レシピ無し。ブロックglowing_night_sproutsの自己ドロップ（採掘） |
| `eternal_starlight:glowing_nightfall_mud` | レシピ無し。ブロックglowing_nightfall_mudの自己ドロップ（採掘） |
| `eternal_starlight:glowing_parasol_grass` | レシピ無し。チェスト戦利品（cursed_garden） / ブロックglowing_parasol_grassの自己ドロップ（採掘） / ブロックpotted_glowing_parasol_grassのloot table |
| `eternal_starlight:glowing_voidstone` | レシピ無し。ブロックglowing_voidstoneの自己ドロップ（採掘） |
| `eternal_starlight:glowlis` | レシピ無し。ブロックglowlisの自己ドロップ（採掘） |
| `eternal_starlight:golden_coral` | レシピ無し。ブロックgolden_coralの自己ドロップ（採掘） |
| `eternal_starlight:golden_coral_block` | レシピ無し。ブロックgolden_coral_blockの自己ドロップ（採掘） |
| `eternal_starlight:golden_coral_fan` | レシピ無し。ブロックgolden_coral_fanの自己ドロップ（採掘） |
| `eternal_starlight:golden_grass` | レシピ無し。ブロックgolden_grassの自己ドロップ（採掘） |
| `eternal_starlight:golden_grass_block` | レシピ無し。ブロックgolden_grass_blockの自己ドロップ（採掘） |
| `eternal_starlight:golem_steel_jet` | レシピ無し。ブロックgolem_steel_jetの自己ドロップ（採掘） |
| `eternal_starlight:green_fantabud` | レシピ無し。ブロックgreen_fantabudの自己ドロップ（採掘） |
| `eternal_starlight:green_fantafern` | レシピ無し。ブロックgreen_fantafernの自己ドロップ（採掘） / ブロックpotted_green_fantafernのloot table |
| `eternal_starlight:green_fantagrass` | レシピ無し。ブロックgreen_fantagrassの自己ドロップ（採掘） |
| `eternal_starlight:hanging_algaleaves` | レシピ無し。ブロックhanging_algaleaves_plantのloot table / ブロックhanging_algaleavesの自己ドロップ（採掘） |
| `eternal_starlight:hanging_fantagrass` | レシピ無し。ブロックhanging_fantagrassの自己ドロップ（採掘） |
| `eternal_starlight:haze_ice` | レシピ無し。ブロックhaze_iceの自己ドロップ（採掘） |
| `eternal_starlight:icicle` | レシピ無し。ブロックicicleの自己ドロップ（採掘） |
| `eternal_starlight:jinglestem_log` | レシピ無し。ブロックjinglestem_logの自己ドロップ（採掘） |
| `eternal_starlight:jinglestem_sapling` | レシピ無し。loot table（gameplay/fishing/junk） / ブロックhanging_algaleaves_plantのloot table / ブロックhanging_algaleavesのloot table / ブロックjinglestem_saplingの自己ドロップ（採掘） / ブロックpotted_jinglestem_saplingのloot table |
| `eternal_starlight:jingling_pickle` | レシピ無し。ブロックjingling_pickleの自己ドロップ（採掘） |
| `eternal_starlight:lumenstem` | レシピ無し。ブロックlumenstem_plantのloot table / ブロックlumenstemの自己ドロップ（採掘） |
| `eternal_starlight:luminaris` | レシピ無し。loot table（gameplay/fishing/fish） / mob luminaris のドロップ |
| `eternal_starlight:luminis` | レシピ無し。ブロックluminisの自己ドロップ（採掘） |
| `eternal_starlight:luminofish` | レシピ無し。loot table（gameplay/fishing/fish） / mob luminofish のドロップ |
| `eternal_starlight:lunar_berries` | レシピ無し。loot table（bosses/boss_common） / mob ent のドロップ / チェスト戦利品（cursed_garden） / チェスト戦利品（golem_forge） / ブロックberries_vines_plantのloot table / ブロックberries_vinesのloot table / ブロックcyan_lunar_leavesのloot table / ブロックlunar_leavesのloot table / ブロックpurple_lunar_leavesのloot table |
| `eternal_starlight:lunar_bush` | レシピ無し。ブロックlunar_bushの自己ドロップ（採掘） |
| `eternal_starlight:lunar_grass` | レシピ無し。ブロックlunar_grassの自己ドロップ（採掘） |
| `eternal_starlight:lunar_leaves` | レシピ無し。ブロックlunar_leavesの自己ドロップ（採掘） |
| `eternal_starlight:lunar_log` | レシピ無し。ブロックlunar_logの自己ドロップ（採掘） |
| `eternal_starlight:lunar_reed` | レシピ無し。ブロックlunar_reedの自己ドロップ（採掘） |
| `eternal_starlight:lunar_sapling` | レシピ無し。ブロックcyan_lunar_leavesのloot table / ブロックlunar_leavesのloot table / ブロックlunar_saplingの自己ドロップ（採掘） / ブロックpotted_lunar_saplingのloot table / ブロックpurple_lunar_leavesのloot table |
| `eternal_starlight:lunar_vine` | レシピ無し。ブロックlunar_vineの自己ドロップ（採掘） |
| `eternal_starlight:lunaris_cactus` | レシピ無し。ブロックlunaris_cactusの自己ドロップ（採掘） |
| `eternal_starlight:lunaris_cactus_fruit` | レシピ無し。ブロックlunaris_cactusのloot table |
| `eternal_starlight:malarite` | 循環参照レシピのため解決不能。world evidence で判定: mob stranghoul のドロップ / ブロックgrimstone_malarite_oreのloot table / ブロックnightfall_mud_malarite_oreのloot table / ブロックpacked_nightfall_mud_malarite_oreのloot table / ブロックvoidstone_malarite_oreのloot table |
| `eternal_starlight:marimold` | レシピ無し。ブロックmarimold_blockのloot table / ブロックmarimoldの自己ドロップ（採掘） |
| `eternal_starlight:marimold_block` | レシピ無し。ブロックmarimold_blockの自己ドロップ（採掘） |
| `eternal_starlight:marimold_stem` | レシピ無し。ブロックmarimold_stemの自己ドロップ（採掘） |
| `eternal_starlight:mauve_fern` | レシピ無し。ブロックmauve_fernの自己ドロップ（採掘） |
| `eternal_starlight:moonlight_bush` | レシピ無し。ブロックmoonlight_bushの自己ドロップ（採掘） |
| `eternal_starlight:moonlight_duckweed` | レシピ無し。loot table（gameplay/fishing/junk） / ブロックmoonlight_duckweedの自己ドロップ（採掘） |
| `eternal_starlight:moonlight_lily_pad` | レシピ無し。loot table（gameplay/fishing/junk） / ブロックmoonlight_lily_padの自己ドロップ（採掘） |
| `eternal_starlight:mossy_dusted_gravel` | レシピ無し。ブロックmossy_dusted_gravelの自己ドロップ（採掘） |
| `eternal_starlight:music_disc_deep_blue` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_dusk_o_ereyesterday` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_fake_light` | レシピ無し。loot table（bosses/lunar_monstrosity） |
| `eternal_starlight:music_disc_les_iles_du_ciel` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_mechanical_fossil` | レシピ無し。loot table（bosses/starlight_golem） |
| `eternal_starlight:music_disc_moonlight` | レシピ無し。loot table（bosses/lunar_monstrosity） |
| `eternal_starlight:music_disc_nest` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_nest_ii` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_optimized_option` | レシピ無し。loot table（bosses/the_gatekeeper） |
| `eternal_starlight:music_disc_posterity` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_profundity` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_solaris` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_stars_shining_upon_the_sea` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_the_dark_side` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_the_thorny_reign` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_tranquility` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_tranquility_ii` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_viridescent` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_wailing_well` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:music_disc_whisper_of_the_stars` | レシピ無し。チェスト戦利品（music_discs） |
| `eternal_starlight:night_sprouts` | レシピ無し。ブロックnight_sproutsの自己ドロップ（採掘） |
| `eternal_starlight:nightfall_dirt` | レシピ無し。ブロックgolden_grass_blockのloot table / ブロックnightfall_dirt_pathのloot table / ブロックnightfall_dirtの自己ドロップ（採掘） / ブロックnightfall_farmlandのloot table / ブロックnightfall_grass_blockのloot table / ブロックnightfall_podzolのloot table / ブロックtenacious_nightfall_grass_blockのloot table |
| `eternal_starlight:nightfall_grass_block` | レシピ無し。ブロックnightfall_grass_blockの自己ドロップ（採掘） |
| `eternal_starlight:nightfall_mud` | レシピ無し。ブロックfantasy_grass_blockのloot table / ブロックnightfall_mudの自己ドロップ（採掘） |
| `eternal_starlight:nightfall_podzol` | レシピ無し。ブロックnightfall_podzolの自己ドロップ（採掘） |
| `eternal_starlight:nightfall_spider_eye` | レシピ無し。mob nightfall_spider のドロップ |
| `eternal_starlight:nightfan` | レシピ無し。ブロックnightfanの自己ドロップ（採掘） / ブロックpotted_nightfanのloot table |
| `eternal_starlight:nightfan_bush` | レシピ無し。ブロックnightfan_bushの自己ドロップ（採掘） |
| `eternal_starlight:nocturnal_millet` | レシピ無し。ブロックnocturnal_millet_panicleのloot table |
| `eternal_starlight:nocturnal_millet_seeds` | レシピ無し。ブロックnocturnal_millet_panicleのloot table / ブロックnocturnal_millet_stalkのloot table / ブロックthioquartz_blockのloot table |
| `eternal_starlight:northland_leaves` | レシピ無し。ブロックnorthland_leavesの自己ドロップ（採掘） |
| `eternal_starlight:northland_log` | レシピ無し。ブロックnorthland_logの自己ドロップ（採掘） |
| `eternal_starlight:northland_sapling` | レシピ無し。ブロックnorthland_leavesのloot table / ブロックnorthland_saplingの自己ドロップ（採掘） / ブロックpotted_northland_saplingのloot table |
| `eternal_starlight:orange_scarlet_bud` | レシピ無し。ブロックorange_scarlet_budの自己ドロップ（採掘） |
| `eternal_starlight:orbflora` | レシピ無し。ブロックorbflora_plantのloot table / ブロックorbfloraの自己ドロップ（採掘） |
| `eternal_starlight:orbflora_light` | レシピ無し。ブロックorbflora_lightの自己ドロップ（採掘） |
| `eternal_starlight:oxidized_alloy_furnace` | レシピ無し。loot table（bosses/starlight_golem） / ブロックoxidized_alloy_furnaceの自己ドロップ（採掘） |
| `eternal_starlight:oxidized_golem_steel_ingot` | 循環参照レシピのため解決不能。world evidence で判定: loot table（bosses/starlight_golem） / チェスト戦利品（golem_forge） |
| `eternal_starlight:oxidized_golem_steel_jet` | レシピ無し。ブロックoxidized_golem_steel_jetの自己ドロップ（採掘） |
| `eternal_starlight:parasol_grass` | レシピ無し。ブロックparasol_grassの自己ドロップ（採掘） / ブロックpotted_parasol_grassのloot table |
| `eternal_starlight:pearl_necklace` | レシピ無し。loot table（gameplay/fishing/treasure） |
| `eternal_starlight:pink_rose` | レシピ無し。ブロックpink_roseの自己ドロップ（採掘） / ブロックpotted_pink_roseのloot table |
| `eternal_starlight:pink_rose_bush` | レシピ無し。ブロックpink_rose_bushの自己ドロップ（採掘） |
| `eternal_starlight:pungency_fruit` | レシピ無し。loot table（gameplay/stranghoul_bartering） / mob stranghoul のドロップ / ブロックpungency_fruit_vinesのloot table |
| `eternal_starlight:pungency_fruit_seeds` | レシピ無し。loot table（gameplay/stranghoul_bartering） / mob stranghoul のドロップ / ブロックpungency_fruit_vinesのloot table |
| `eternal_starlight:pungency_fruit_upgrade_smithing_template` | 循環参照レシピのため解決不能。world evidence で判定: loot table（gameplay/stranghoul_bartering） |
| `eternal_starlight:purple_lunar_leaves` | レシピ無し。ブロックpurple_lunar_leavesの自己ドロップ（採掘） |
| `eternal_starlight:purple_scarlet_bud` | レシピ無し。ブロックpurple_scarlet_budの自己ドロップ（採掘） |
| `eternal_starlight:ratlin_meat` | レシピ無し。mob ratlin のドロップ |
| `eternal_starlight:raw_aethersent` | 循環参照レシピのため解決不能。world evidence で判定: loot table（gameplay/fishing/treasure） / mob aethersent_golem のドロップ / mob creteor のドロップ / mob tiny_creteor のドロップ |
| `eternal_starlight:raw_amaramber` | 循環参照レシピのため解決不能。world evidence で判定: ブロックtorreya_campfireのloot table |
| `eternal_starlight:raw_deepsilver` | 循環参照レシピのため解決不能。world evidence で判定: ブロックeternal_ice_deepsilver_oreのloot table / ブロックgrimstone_deepsilver_oreのloot table / ブロックhaze_ice_deepsilver_oreのloot table / ブロックnightfall_mud_deepsilver_oreのloot table / ブロックpacked_nightfall_mud_deepsilver_oreのloot table / ブロックvoidstone_deepsilver_oreのloot table |
| `eternal_starlight:raw_flowglaze` | レシピ無し。ブロックraw_flowglazeの自己ドロップ（採掘） |
| `eternal_starlight:red_crystal_moss_block` | レシピ無し。ブロックred_crystal_moss_blockの自己ドロップ（採掘） |
| `eternal_starlight:red_crystal_roots` | レシピ無し。ブロックred_crystal_rootsの自己ドロップ（採掘） |
| `eternal_starlight:red_crystalfleur` | レシピ無し。ブロックpotted_red_crystalfleurのloot table / ブロックred_crystalfleurの自己ドロップ（採掘） |
| `eternal_starlight:red_crystalfleur_vine` | レシピ無し。ブロックred_crystalfleur_vineの自己ドロップ（採掘） |
| `eternal_starlight:red_crystallized_lunar_log` | レシピ無し。ブロックred_crystallized_lunar_logの自己ドロップ（採掘） |
| `eternal_starlight:red_scarlet_bud` | レシピ無し。ブロックred_scarlet_budの自己ドロップ（採掘） |
| `eternal_starlight:red_starlight_crystal_block` | レシピ無し。ブロックred_starlight_crystal_blockの自己ドロップ（採掘） |
| `eternal_starlight:red_starlight_crystal_cluster` | レシピ無し。ブロックred_starlight_crystal_clusterの自己ドロップ（採掘） |
| `eternal_starlight:red_starlight_crystal_shard` | レシピ無し。mob crystallized_moth のドロップ / ブロックblooming_red_starlight_crystal_clusterのloot table / ブロックred_starlight_crystal_clusterのloot table |
| `eternal_starlight:red_velvetumoss` | レシピ無し。ブロックred_velvetumossの自己ドロップ（採掘） |
| `eternal_starlight:red_velvetumoss_flower` | レシピ無し。ブロックpotted_red_velvetumoss_flowerのloot table / ブロックred_velvetumoss_flowerの自己ドロップ（採掘） |
| `eternal_starlight:red_velvetumoss_villi` | レシピ無し。ブロックred_velvetumoss_villiの自己ドロップ（採掘） |
| `eternal_starlight:redstone_doomeden_keyhole` | レシピ無し。ブロックredstone_doomeden_keyholeの自己ドロップ（採掘） |
| `eternal_starlight:reinforced_dusk_light` | レシピ無し。ブロックreinforced_dusk_lightの自己ドロップ（採掘） |
| `eternal_starlight:rookfish` | レシピ無し。loot table（gameplay/fishing/fish） / mob rookfish のドロップ |
| `eternal_starlight:rookfish_air_sac` | レシピ無し。loot table（gameplay/fishing/fish） / mob rookfish のドロップ |
| `eternal_starlight:rotten_flesh_jerky` | レシピ無し。loot table（gameplay/stranghoul_bartering） |
| `eternal_starlight:sacred_lanternvine` | レシピ無し。ブロックhanging_sacred_lanternvineのloot table / ブロックsacred_lanternvineの自己ドロップ（採掘） |
| `eternal_starlight:sacred_starlight_flower` | レシピ無し。ブロックpotted_sacred_starlight_flowerのloot table / ブロックsacred_starlight_flowerの自己ドロップ（採掘） |
| `eternal_starlight:saltpeter_powder` | 循環参照レシピのため解決不能。world evidence で判定: loot table（gameplay/stranghoul_bartering） / チェスト戦利品（cursed_garden） / チェスト戦利品（golem_forge） / ブロックeternal_ice_saltpeter_oreのloot table / ブロックgrimstone_saltpeter_oreのloot table / ブロックhaze_ice_saltpeter_oreのloot table / ブロックvoidstone_saltpeter_oreのloot table |
| `eternal_starlight:scarlet_grass` | レシピ無し。ブロックscarlet_grassの自己ドロップ（採掘） |
| `eternal_starlight:scarlet_leaves` | レシピ無し。ブロックscarlet_leavesの自己ドロップ（採掘） |
| `eternal_starlight:scarlet_leaves_pile` | レシピ無し。ブロックscarlet_leaves_pileの自己ドロップ（採掘） |
| `eternal_starlight:scarlet_log` | レシピ無し。ブロックscarlet_logの自己ドロップ（採掘） |
| `eternal_starlight:scarlet_sapling` | レシピ無し。ブロックpotted_scarlet_saplingのloot table / ブロックscarlet_leavesのloot table / ブロックscarlet_saplingの自己ドロップ（採掘） |
| `eternal_starlight:sea_rosa` | レシピ無し。ブロックsea_rosaの自己ドロップ（採掘） |
| `eternal_starlight:seeker_tentacle` | レシピ無し。mob seeker のドロップ |
| `eternal_starlight:shadegrieve` | レシピ無し。ブロックshadegrieveの自己ドロップ（採掘） |
| `eternal_starlight:shadow_snail_meat` | レシピ無し。mob shadow_snail のドロップ |
| `eternal_starlight:shadow_snail_shell` | レシピ無し。mob shadow_snail のドロップ |
| `eternal_starlight:shining_mushroom` | レシピ無し。ブロックpotted_shining_mushroomのloot table / ブロックshining_mushroom_blockのloot table / ブロックshining_mushroomの自己ドロップ（採掘） |
| `eternal_starlight:shining_mushroom_block` | レシピ無し。ブロックshining_mushroom_blockの自己ドロップ（採掘） |
| `eternal_starlight:shining_mushroom_stem` | レシピ無し。ブロックshining_mushroom_stemの自己ドロップ（採掘） |
| `eternal_starlight:shivering_gel` | レシピ無し。mob crystallized_moth のドロップ |
| `eternal_starlight:small_glowing_night_sprouts` | レシピ無し。ブロックsmall_glowing_night_sproutsの自己ドロップ（採掘） |
| `eternal_starlight:small_night_sprouts` | レシピ無し。ブロックsmall_night_sproutsの自己ドロップ（採掘） |
| `eternal_starlight:soul_dew` | レシピ無し。loot table（bosses/lunar_monstrosity） / mob tangled のドロップ |
| `eternal_starlight:spiral_kelp` | レシピ無し。loot table（gameplay/fishing/junk） / ブロックspiral_kelp_plantのloot table / ブロックspiral_kelpの自己ドロップ（採掘） |
| `eternal_starlight:springstone` | レシピ無し。ブロックspringstoneの自己ドロップ（採掘） |
| `eternal_starlight:starcore` | 循環参照レシピのため解決不能。world evidence で判定: ブロックeternal_ice_starcore_oreのloot table / ブロックgrimstone_starcore_oreのloot table / ブロックhaze_ice_starcore_oreのloot table / ブロックvoidstone_starcore_oreのloot table |
| `eternal_starlight:starcore_light` | レシピ無し。ブロックstarcore_lightの自己ドロップ（採掘） |
| `eternal_starlight:starfire` | レシピ無し。loot table（gameplay/starfire_bird_gift） |
| `eternal_starlight:starfire_bird_nest` | レシピ無し。ブロックstarfire_bird_nestの自己ドロップ（採掘） |
| `eternal_starlight:starfire_upgrade_smithing_template` | 循環参照レシピのため解決不能。world evidence で判定: チェスト戦利品（cursed_garden） / チェスト戦利品（golem_forge） |
| `eternal_starlight:starlight_flower` | レシピ無し。ブロックpotted_starlight_flowerのloot table / ブロックstarlight_flowerの自己ドロップ（採掘） |
| `eternal_starlight:starlight_seagrass` | レシピ無し。ブロックstarlight_seagrassの自己ドロップ（採掘） |
| `eternal_starlight:starlight_torchflower` | レシピ無し。ブロックpotted_starlight_torchflowerのloot table / ブロックstarlight_torchflowerの自己ドロップ（採掘） |
| `eternal_starlight:starlit_diamond` | 循環参照レシピのため解決不能。world evidence で判定: ブロックeternal_ice_starlit_diamond_oreのloot table / ブロックgrimstone_starlit_diamond_oreのloot table / ブロックhaze_ice_starlit_diamond_oreのloot table / ブロックvoidstone_starlit_diamond_oreのloot table |
| `eternal_starlight:starlit_lily_pad` | レシピ無し。loot table（gameplay/fishing/junk） / ブロックstarlit_lily_padの自己ドロップ（採掘） |
| `eternal_starlight:stellafly_bush` | レシピ無し。ブロックstellafly_bushの自己ドロップ（採掘） |
| `eternal_starlight:stellagmite` | レシピ無し。ブロックmolten_stellagmiteのloot table / ブロックstellagmiteの自己ドロップ（採掘） |
| `eternal_starlight:stonett` | レシピ無し。ブロックstonettの自己ドロップ（採掘） |
| `eternal_starlight:stripped_banyin_log` | レシピ無し。ブロックstripped_banyin_logの自己ドロップ（採掘） |
| `eternal_starlight:stripped_cradlewood_log` | レシピ無し。ブロックstripped_cradlewood_logの自己ドロップ（採掘） |
| `eternal_starlight:stripped_jinglestem_log` | レシピ無し。ブロックstripped_jinglestem_logの自己ドロップ（採掘） |
| `eternal_starlight:stripped_lunar_log` | レシピ無し。ブロックstripped_lunar_logの自己ドロップ（採掘） |
| `eternal_starlight:stripped_northland_log` | レシピ無し。ブロックstripped_northland_logの自己ドロップ（採掘） |
| `eternal_starlight:stripped_scarlet_log` | レシピ無し。ブロックstripped_scarlet_logの自己ドロップ（採掘） |
| `eternal_starlight:stripped_torreya_log` | レシピ無し。ブロックstripped_torreya_logの自己ドロップ（採掘） |
| `eternal_starlight:sunset_thornbloom` | レシピ無し。ブロックpotted_sunset_thornbloomのloot table / ブロックsunset_thornbloomの自己ドロップ（採掘） |
| `eternal_starlight:swamp_rose` | レシピ無し。ブロックpotted_swamp_roseのloot table / ブロックswamp_roseの自己ドロップ（採掘） |
| `eternal_starlight:tall_crescent_grass` | レシピ無し。ブロックtall_crescent_grassの自己ドロップ（採掘） |
| `eternal_starlight:tall_gladespike` | レシピ無し。ブロックtall_gladespikeの自己ドロップ（採掘） |
| `eternal_starlight:tall_glowing_crescent_grass` | レシピ無し。ブロックtall_glowing_crescent_grassの自己ドロップ（採掘） |
| `eternal_starlight:tall_golden_grass` | レシピ無し。ブロックtall_golden_grassの自己ドロップ（採掘） |
| `eternal_starlight:tangled_skull` | レシピ無し。loot table（bosses/lunar_monstrosity） / mob tangled_skull のドロップ / ブロックtangled_skullの自己ドロップ（採掘） / ブロックtangled_wall_skullのloot table |
| `eternal_starlight:tenacious_nightfall_grass_block` | レシピ無し。ブロックtenacious_nightfall_grass_blockの自己ドロップ（採掘） |
| `eternal_starlight:tenacious_petal` | レシピ無し。loot table（bosses/lunar_monstrosity） |
| `eternal_starlight:tenacious_vine` | レシピ無し。loot table（bosses/lunar_monstrosity） |
| `eternal_starlight:tentacles_coral` | レシピ無し。ブロックtentacles_coralの自己ドロップ（採掘） |
| `eternal_starlight:tentacles_coral_block` | レシピ無し。ブロックtentacles_coral_blockの自己ドロップ（採掘） |
| `eternal_starlight:tentacles_coral_fan` | レシピ無し。ブロックtentacles_coral_fanの自己ドロップ（採掘） |
| `eternal_starlight:thermabyssal_magma_block` | レシピ無し。ブロックthermabyssal_magma_blockの自己ドロップ（採掘） |
| `eternal_starlight:thermabysslate` | レシピ無し。ブロックthermabyssal_geyserのloot table / ブロックthermabysslateの自己ドロップ（採掘） |
| `eternal_starlight:thermal_springstone` | レシピ無し。ブロックthermal_springstoneの自己ドロップ（採掘） |
| `eternal_starlight:thin_eternal_ice` | レシピ無し。ブロックthin_eternal_iceの自己ドロップ（採掘） |
| `eternal_starlight:thioquartz_cluster` | レシピ無し。ブロックthioquartz_clusterの自己ドロップ（採掘） |
| `eternal_starlight:thioquartz_shard` | レシピ無し。loot table（gameplay/stranghoul_bartering） / ブロックthioquartz_clusterのloot table |
| `eternal_starlight:tooth_of_hunger` | レシピ無し。mob thirst_walker のドロップ |
| `eternal_starlight:torreya_leaves` | レシピ無し。ブロックtorreya_leavesの自己ドロップ（採掘） |
| `eternal_starlight:torreya_log` | レシピ無し。ブロックtorreya_logの自己ドロップ（採掘） |
| `eternal_starlight:torreya_sapling` | レシピ無し。ブロックpotted_torreya_saplingのloot table / ブロックtorreya_leavesのloot table / ブロックtorreya_saplingの自己ドロップ（採掘） |
| `eternal_starlight:torreya_vines` | レシピ無し。ブロックtorreya_vines_plantのloot table / ブロックtorreya_vinesの自己ドロップ（採掘） |
| `eternal_starlight:toxite` | レシピ無し。ブロックtoxiteの自己ドロップ（採掘） |
| `eternal_starlight:twilight_sand` | レシピ無し。ブロックtwilight_sandの自己ドロップ（採掘） |
| `eternal_starlight:twilvewyrm_herb` | レシピ無し。ブロックtwilvewyrm_herbの自己ドロップ（採掘） |
| `eternal_starlight:twining_armor_trim_smithing_template` | 循環参照レシピのため解決不能。world evidence で判定: loot table（bosses/lunar_monstrosity） |
| `eternal_starlight:unrealium_block` | 循環参照レシピのため解決不能。world evidence で判定: ブロックunrealium_blockの自己ドロップ（採掘） |
| `eternal_starlight:velvetumoss` | レシピ無し。ブロックvelvetumossの自己ドロップ（採掘） |
| `eternal_starlight:velvetumoss_ball` | レシピ無し。ブロックvelvetumossのloot table |
| `eternal_starlight:velvetumoss_villi` | レシピ無し。ブロックvelvetumoss_villiの自己ドロップ（採掘） |
| `eternal_starlight:vividstalk` | レシピ無し。ブロックpotted_vividstalkのloot table / ブロックvividstalkの自己ドロップ（採掘） |
| `eternal_starlight:voidstone_spike` | レシピ無し。ブロックvoidstone_spikeの自己ドロップ（採掘） |
| `eternal_starlight:wand_of_teleportation` | レシピ無し。loot table（bosses/lunar_monstrosity） |
| `eternal_starlight:warhammer_pendant` | レシピ無し。チェスト戦利品（accessories） |
| `eternal_starlight:whisperbloom` | レシピ無し。ブロックpotted_whisperbloomのloot table / ブロックwhisperbloomの自己ドロップ（採掘） |
| `eternal_starlight:white_yeti_fur` | 循環参照レシピのため解決不能。world evidence で判定: mob yeti のドロップ / ブロックwhite_yeti_furの自己ドロップ（採掘） |
| `eternal_starlight:wick_grass` | レシピ無し。ブロックwick_grassの自己ドロップ（採掘） |
| `eternal_starlight:withered_desert_amethysia` | レシピ無し。ブロックpotted_withered_desert_amethysiaのloot table / ブロックwithered_desert_amethysiaの自己ドロップ（採掘） |
| `eternal_starlight:withered_starlight_flower` | レシピ無し。ブロックpotted_withered_starlight_flowerのloot table / ブロックwithered_starlight_flowerの自己ドロップ（採掘） |

## 独自レシピ型（INFUSE）の節

非バニラ recipe type は無し。

## 鉱石ブロックの節

| ブロック id | 分類 | ドロップ | 根拠 |
|---|---|---|---|
| `eternal_starlight:eternal_ice_deepsilver_ore` | ORE_BLOCK | `eternal_starlight:raw_deepsilver` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:eternal_ice_redstone_ore` | VANILLA_DROP | `minecraft:redstone` | バニラアイテムをドロップする鉱石ブロック（minecraft:redstone）。ProjectE本体が既に値を持つ領域のためスコープ外 |
| `eternal_starlight:eternal_ice_saltpeter_ore` | ORE_BLOCK | `eternal_starlight:saltpeter_powder` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:saltpeter_powder）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:eternal_ice_starcore_ore` | ORE_BLOCK | `eternal_starlight:starcore` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starcore）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:eternal_ice_starlit_diamond_ore` | ORE_BLOCK | `eternal_starlight:starlit_diamond` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starlit_diamond）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:grimstone_deepsilver_ore` | ORE_BLOCK | `eternal_starlight:raw_deepsilver` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:grimstone_malarite_ore` | ORE_BLOCK | `eternal_starlight:malarite` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:malarite）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:grimstone_redstone_ore` | VANILLA_DROP | `minecraft:redstone` | バニラアイテムをドロップする鉱石ブロック（minecraft:redstone）。ProjectE本体が既に値を持つ領域のためスコープ外 |
| `eternal_starlight:grimstone_saltpeter_ore` | ORE_BLOCK | `eternal_starlight:saltpeter_powder` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:saltpeter_powder）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:grimstone_starcore_ore` | ORE_BLOCK | `eternal_starlight:starcore` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starcore）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:grimstone_starlit_diamond_ore` | ORE_BLOCK | `eternal_starlight:starlit_diamond` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starlit_diamond）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:haze_ice_deepsilver_ore` | ORE_BLOCK | `eternal_starlight:raw_deepsilver` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:haze_ice_redstone_ore` | VANILLA_DROP | `minecraft:redstone` | バニラアイテムをドロップする鉱石ブロック（minecraft:redstone）。ProjectE本体が既に値を持つ領域のためスコープ外 |
| `eternal_starlight:haze_ice_saltpeter_ore` | ORE_BLOCK | `eternal_starlight:saltpeter_powder` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:saltpeter_powder）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:haze_ice_starcore_ore` | ORE_BLOCK | `eternal_starlight:starcore` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starcore）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:haze_ice_starlit_diamond_ore` | ORE_BLOCK | `eternal_starlight:starlit_diamond` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starlit_diamond）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:nightfall_mud_deepsilver_ore` | ORE_BLOCK | `eternal_starlight:raw_deepsilver` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:nightfall_mud_malarite_ore` | ORE_BLOCK | `eternal_starlight:malarite` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:malarite）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:packed_nightfall_mud_deepsilver_ore` | ORE_BLOCK | `eternal_starlight:raw_deepsilver` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:packed_nightfall_mud_malarite_ore` | ORE_BLOCK | `eternal_starlight:malarite` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:malarite）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:voidstone_deepsilver_ore` | ORE_BLOCK | `eternal_starlight:raw_deepsilver` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:raw_deepsilver）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:voidstone_malarite_ore` | ORE_BLOCK | `eternal_starlight:malarite` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:malarite）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:voidstone_redstone_ore` | VANILLA_DROP | `minecraft:redstone` | バニラアイテムをドロップする鉱石ブロック（minecraft:redstone）。ProjectE本体が既に値を持つ領域のためスコープ外 |
| `eternal_starlight:voidstone_saltpeter_ore` | ORE_BLOCK | `eternal_starlight:saltpeter_powder` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:saltpeter_powder）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:voidstone_starcore_ore` | ORE_BLOCK | `eternal_starlight:starcore` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starcore）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |
| `eternal_starlight:voidstone_starlit_diamond_ore` | ORE_BLOCK | `eternal_starlight:starlit_diamond` | 母岩系の鉱石ブロック。ドロップ（eternal_starlight:starlit_diamond）側に値を付けるため、ブロック本体には値を付けない（同一ドロップを出す母岩が複数あると最安ルートで全体価格が崩れるのを防ぐ） |

### ドロップ -> 母岩 の対応表

同じ落とし物を複数の母岩が出す構図（母岩によっては単独）。

| ドロップ id | 母岩ブロック |
|---|---|
| `eternal_starlight:malarite` | `eternal_starlight:grimstone_malarite_ore`, `eternal_starlight:nightfall_mud_malarite_ore`, `eternal_starlight:packed_nightfall_mud_malarite_ore`, `eternal_starlight:voidstone_malarite_ore` |
| `eternal_starlight:raw_deepsilver` | `eternal_starlight:eternal_ice_deepsilver_ore`, `eternal_starlight:grimstone_deepsilver_ore`, `eternal_starlight:haze_ice_deepsilver_ore`, `eternal_starlight:nightfall_mud_deepsilver_ore`, `eternal_starlight:packed_nightfall_mud_deepsilver_ore`, `eternal_starlight:voidstone_deepsilver_ore` |
| `eternal_starlight:saltpeter_powder` | `eternal_starlight:eternal_ice_saltpeter_ore`, `eternal_starlight:grimstone_saltpeter_ore`, `eternal_starlight:haze_ice_saltpeter_ore`, `eternal_starlight:voidstone_saltpeter_ore` |
| `eternal_starlight:starcore` | `eternal_starlight:eternal_ice_starcore_ore`, `eternal_starlight:grimstone_starcore_ore`, `eternal_starlight:haze_ice_starcore_ore`, `eternal_starlight:voidstone_starcore_ore` |
| `eternal_starlight:starlit_diamond` | `eternal_starlight:eternal_ice_starlit_diamond_ore`, `eternal_starlight:grimstone_starlit_diamond_ore`, `eternal_starlight:haze_ice_starlit_diamond_ore`, `eternal_starlight:voidstone_starlit_diamond_ore` |
| `minecraft:redstone` | `eternal_starlight:eternal_ice_redstone_ore`, `eternal_starlight:grimstone_redstone_ore`, `eternal_starlight:haze_ice_redstone_ore`, `eternal_starlight:voidstone_redstone_ore` |

## PRIM ∩ 強制0 の節

PRIM（値付け対象）なのに `c:ores`/`c:raw_materials` 経由で ProjectE が自動的に 0 を強制する id。ここに値を書いても静かに消える。

- `eternal_starlight:raw_aethersent`
- `eternal_starlight:raw_amaramber`
- `eternal_starlight:thermal_springstone`

## 未判定の節

| id | 理由 |
|---|---|
| `eternal_starlight:blooming_armor_trim_smithing_template` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:blossom_of_stars` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:broken_doomeden_bone` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:butterfly_wings_amulet` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:chiseled_flare_pillar` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:cut_flare_brick_slab` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:cut_flare_brick_stairs` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:cut_flare_brick_wall` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:cut_flare_bricks` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:cut_flare_tile_slab` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:cut_flare_tile_stairs` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:cut_flare_tile_wall` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:cut_flare_tiles` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:doomeden_carrion` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:doomeden_rag` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:eye_of_doom` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:flare_brick` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:flare_brick_slab` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:flare_brick_stairs` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:flare_brick_wall` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:flare_bricks` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:flare_tile_slab` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:flare_tile_stairs` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:flare_tile_wall` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:flare_tiles` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:flesh_grinder` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:keeper_armor_trim_smithing_template` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:living_arm` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:loot_bag` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:music_disc_brisk` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:music_disc_ether_rain` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:music_disc_sacred_desert` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:music_disc_spirit` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:rotten_ham` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:shattered_sword_blade` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:starfire_bird_egg` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |
| `eternal_starlight:starlight_silver_coin` | レシピ・loot table・GEARタグのいずれからも根拠を出せない未判定 |

## lang キーの補足除外（本体 id ではないサブキー）

- `item.eternal_starlight.music_disc_brisk.desc`
- `item.eternal_starlight.music_disc_deep_blue.desc`
- `item.eternal_starlight.music_disc_dusk_o_ereyesterday.desc`
- `item.eternal_starlight.music_disc_ether_rain.desc`
- `item.eternal_starlight.music_disc_fake_light.desc`
- `item.eternal_starlight.music_disc_les_iles_du_ciel.desc`
- `item.eternal_starlight.music_disc_mechanical_fossil.desc`
- `item.eternal_starlight.music_disc_moonlight.desc`
- `item.eternal_starlight.music_disc_nest.desc`
- `item.eternal_starlight.music_disc_nest_ii.desc`
- `item.eternal_starlight.music_disc_optimized_option.desc`
- `item.eternal_starlight.music_disc_posterity.desc`
- `item.eternal_starlight.music_disc_profundity.desc`
- `item.eternal_starlight.music_disc_sacred_desert.desc`
- `item.eternal_starlight.music_disc_solaris.desc`
- `item.eternal_starlight.music_disc_spirit.desc`
- `item.eternal_starlight.music_disc_stars_shining_upon_the_sea.desc`
- `item.eternal_starlight.music_disc_the_dark_side.desc`
- `item.eternal_starlight.music_disc_the_thorny_reign.desc`
- `item.eternal_starlight.music_disc_tranquility.desc`
- `item.eternal_starlight.music_disc_tranquility_ii.desc`
- `item.eternal_starlight.music_disc_viridescent.desc`
- `item.eternal_starlight.music_disc_wailing_well.desc`
- `item.eternal_starlight.music_disc_whisper_of_the_stars.desc`
- `item.eternal_starlight.smithing_template.flowglaze_upgrade.additions_slot_description`
- `item.eternal_starlight.smithing_template.flowglaze_upgrade.applies_to`
- `item.eternal_starlight.smithing_template.flowglaze_upgrade.base_slot_description`
- `item.eternal_starlight.smithing_template.flowglaze_upgrade.ingredients`
- `item.eternal_starlight.smithing_template.pungency_fruit_upgrade.additions_slot_description`
- `item.eternal_starlight.smithing_template.pungency_fruit_upgrade.applies_to`
- `item.eternal_starlight.smithing_template.pungency_fruit_upgrade.base_slot_description`
- `item.eternal_starlight.smithing_template.pungency_fruit_upgrade.ingredients`
- `item.eternal_starlight.smithing_template.starfire_upgrade.additions_slot_description`
- `item.eternal_starlight.smithing_template.starfire_upgrade.applies_to`
- `item.eternal_starlight.smithing_template.starfire_upgrade.base_slot_description`
- `item.eternal_starlight.smithing_template.starfire_upgrade.ingredients`
