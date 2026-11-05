# §6 検証 — EMC for Eternal Starlight 0.1.0

2026-11-05、検証用 server の複製 `_work/emc-four-20261105/server-eternalstarlight-1211/`
（port 26571）で実施。共有の検証用 server（`_research/v1211-hosts/server/`）は編集していない。
ホスト Eternal Starlight + ProjectE + 本アドオン jar を複製の `mods/` に入れ、
headless dedicated server を stdin へ `reload` → `stop` を流して起動した。
実機確認（runClient）は依頼の禁止により未実施。

## 環境

| | 1.21.1 NeoForge |
|---|---|
| 追加した jar | `emc-for-eternal-starlight-0.1.0+neoforge-1.21.1.jar`（4874 B、SHA-256 `c879a225c928c72ffd6a1bc94a4aa5c06e8a7788d82b820bbd771a19ecc0f275`） |
| ホスト | `eternalstarlight-0.9.1+1.21.1+neoforge.jar`（`version="0.9.1+1.21.1+neoforge"`） |
| ProjectE | `ProjectE-1.21.1-PE1.1.0.jar` |
| 依存修正 | なし。`neoforge.mods.toml` の `eternal_starlight` 依存 `[0.9.1,)` はホストの生 version `0.9.1+1.21.1+neoforge` の先頭トークン `0.9.1`（Maven ハイフン比較）と一致し、起動した |

1.21.1 の PE1.1.0 は `OnDatapackSyncEvent`（参加または `/reload`）でしか EMC を計算
しない。headless server では `reload` を stdin へ流した（RCON 不要）。複製側の
`config/ProjectE/common.toml` で `debugLogging = true` を有効化して `Considering file`
行を確認した（共有側は未変更）。

実際の値は `config/ProjectE/pregenerated_emc.json`（`usePregenerated = true` で再計算
させて書き出す。既存ファイルは先に削除してから起動した）で確認した。
サーバー開始直前の値（`Registered 2213 EMC values` / `Loaded 2213 values from
pregenerated EMC File`）は古い preg を読んだだけなので、件数表には使わない。

## 結果（実際の pregenerated_emc.json からの計数）

- `pregenerated_emc.json`: 全 **2350** 件（前回 2213 件、+137）。`eternal_starlight:` **865** 件（前回 728 件、+137）。
- `Considering file eternalstarlight_emc:pe_custom_conversions/eternalstarlight_emc.json` を確認済み。
- `Wrote Pregen-file!` / `Registered 2350 EMC values. (took 468 ms)`。parse エラー 0（`Failed to convert custom conversion` の ERROR 行は黄? しても残るが、新規分 0 — 下記 B 増加分なし）。
- `EMC Exploit` 6件（前回と同じ件数・同じ内容）: 3件は vanilla 既存（gold nugget、diorite+cobblestone→andesite、iron nugget）で、残り3件は VALUE_DECISION.md の rule 8（`c:mushrooms` tag member の red/brown mushroom 16→32、タグ member の派生で既知）と rule 10（`velvetumoss_ball` 32=32 の no-print equality case）。ホストの増殖経路は無い。
- 265 件の `values.before` は全て `pregenerated_emc.json` の値と一致（265 件 mismatch 0）。
- `emc_lint.py`: **A = 0**。B = 208（前回 206、+2。内訳は composter 152 + split-recipe 49 + zero-floor 4 + ...。A=0 は本回の根エントリ確定で再確認済み: 252 は 9 の倍数なので `ratio_not_multiple` が出ない）。
- `emc_survey.py --verify-values`: 「265 host id 参照中 0 件が不在」。

## 実際の件数表（pregenerated と survey のクロス集計、2026-11-05 本ターン実測）

| 分類 | 値あり | 値なし | 合計 |
|------|--------|--------|------|
| PRIM | 300 | 8 | 308 |
| AUTO | 454 | 20 | 474 |
| GEAR | 108 | 13 | 121 |
| ORE_BLOCK | 0 | 22 | 22 |
| VANILLA_DROP | 0 | 4 | 4 |
| SKIP | 1 | 144 | 145 |
| `?` | 2 | 35 | 37 |

前回（08:34）の PRIM 294/308、AUTO 388/474、GEAR 45/121 からの変化:
AUTO 388→454（+66）、GEAR 45→108（+63）、PRIM 294→300（+6）、
`?` 0→2（+2: blooming/keeper templates）。新根（VALUE_DECISION rule 7 の 14 件）が伝播し、残りは全て PE 導出経路が無いもの。

### 値なしの内訳（全て「意図して付けない」）

- PRIM 8: クリスタルクラスタ 4（`blue/red/blooming_blue/blooming_red_starlight_crystal_cluster`、rule 6）+ 強制ゼロ raw 4（`raw_aethersent`/`raw_amaramber`/`raw_deepsilver`/`thermal_springstone`、rule 13）。
- AUTO 20: thermal 系 7（`thermal_springstone_bricks` / `..._brick_slab` / `..._brick_stairs` / `..._brick_wall` / `thermal_springstone_slab` / `..._stairs` / `..._wall` — 材料は forced-zero の `thermal_springstone` 自体で ingot 経由でない）+ raw block 3（`raw_aethersent_block`/`raw_amaramber_block`/`raw_deepsilver_block` — forced-zero 品の 9:1 ストレージ）+ ロウソク連鎖 3（`amaramber_candle`/`amaramber_lantern`/`lunaris_cactus_fruit_lantern` — 黒リスト raw を経由する）+ `torreya_campfire`（`c:raw_materials/amaramber` 経由）+ `shadow_snail_pie`（`raw_amaramber` 経由）+ zero-floor slab/pane 5（`twilight_sandstone_slab`/`cut_twilight_sandstone_slab`/`eternal_ice_brick_slab`/`haze_ice_brick_slab`/`reinforced_ice_pane` — 導出値 1/2 未満を ProjectE が 0 に floor する）。
- GEAR 13: レシピ無しの戦利品武器（`glistering_sword`/`glistering_bow`/`glistering_greatsword`/`glistering_morning_star`/`gravity_pickaxe`/`bow_of_blood`/`aurora_deer_antler`/`bonemore`/`doomeden_rapier`/`energy_sword`/`moonring_bow`/`seeds_launcher`/`shattered_sword` — Goety rule 5 と同じ扱いで hand-price しない）。

### positive / negative control

- positive: `eternal_starlight:crinoa` 8、`deepsilver_ingot` 252、`starlit_diamond_block` 8190、`flowglaze_upgrade_smithing_template` 5、`starfire_upgrade_smithing_template` 3312 — 新旧 before と一致。
- negative: `eternal_starlight:raw_aethersent`（absent）、`blue_starlight_crystal_cluster`（absent）、`thermal_springstone_bricks`（absent）、`glistering_sword`（absent）。

### 検証終了条件の値（再現者向け要約）

```
(config/ProjectE/mapping.toml: usePregenerated = true, pregenerated_emc.json を削除してから起動)
(luv: run.sh nogui, stdin reload -> stop)
  Considering file eternalstarlight_emc:pe_custom_conversions/eternalstarlight_emc.json
  Wrote Pregen-file!
  Registered 2350 EMC values
  pregen: eternal_starlight 865 件
  PECore ERROR 新規 0 (Failed to convert custom conversion 行は vanilla 側の既知行)
  EMC Exploit 6 (3 vanilla + 2 rule-8 mushroom tag + 1 rule-10 equality)
(終了後 mapping.toml は diff 空で復元済み。diff mapping.toml.orig mapping.toml は CLEAN)
```

### 共有側への変更（無いことの確認）

- `_research/v1211-hosts/server/` は変更していない。`debugLogging` と `dumpToFile` の TRUE 化は複製側のみ。

## 2026-11-05 再測定（bump2、バニラ値を下げない修正の後）

上の 2350 件 / 265 id は最初のビルド（SHA-256 `c879a225...`）の記録。ホストの
バニラ出力レシピでバニラ値が下がる問題を直した後、同じ複製サーバーで測り直した。

- 使った jar: `emc-for-eternal-starlight-0.1.0+neoforge-1.21.1.jar`
  （4915 B、SHA-256 `1a71ffe81d858c82e2d7fe25badcdb3c6ed6e71493459c1a9bf3220fdb2abc04`）
- 手順: `mods/` に ProjectE + ホスト + 本アドオン、`config/ProjectE/mapping.toml` の
  `usePregenerated = false` / `dumpToFile = false` のまま
  `( sleep 40; echo reload; sleep 60; echo stop ) | sh run.sh nogui`。
  PE1.1.0 は `reload` でしか再計算しないので、起動だけでは値が変わらない。
- 結果: `Registered 2355 EMC values`（1 回目 2350 から +5）。`eternal_starlight:` 865 件。
  `Failed to read conversions` 0。
- A/B（`_work/emc-four-20261105/compare_sisters.py --ns eternal_starlight: --cell 1211`）:
  baseline 1641 -> 2355、`removed 1, added 715`、`NON-ETERNAL_STARLIGHT differences: 0`。
  残る 1 件は `smithing_trim` の合成スタック（`minecraft:iron_chestplate` +
  `eternal_starlight:blooming`、7821 -> 1045）で、アドオンのパターンを持つ mod 内容。
  理由と復元しない判断は `VALUE_DECISION.md` の rule 16。
- `EMC Exploit` 6 件: vanilla 既存 3（iron nugget 252/256、diorite+cobblestone
  ->andesite 17/16、gold nugget 2043/2048）+ `c:mushrooms` + `velvetumoss_ball`
  32=32 + `cinder_brick` 592 -> 524（rule 16 の既知の印刷経路）。
- 変更を戻したこと: `config/ProjectE/mapping.toml` は `usePregenerated = false` /
  `dumpToFile = false`、`custom_emc.json` は `{"comment": "Use the in-game commands
  to edit this file", "entries": []}`、`pregenerated_emc.json` はプローブ前の
  ファイルへ復元（SHA-256 `220603964ba8caa...`）。サーバーは停止（`jps` に java なし、
  port 25621 空き）。

### 静的検査（毎回の変更後に実行する）

```
python3 tools/generate_emc.py --check          # ok: 267 NeoForge ids (exit 0)
python3 tools/check_emc_safety.py              # OK: no aggregate tag ... (exit 0)
python3 tools/check_emc_safety.py --inject-tag forge:ingots   # FAIL (exit 1, 検出できることの確認)
```

`check_emc_safety.py` は `values.before` と `conversions` の ingredient に、値の
異なる tag が混ざっていないかを見る。tag を ingredient に使うと ProjectE は
最安メンバーで解決するので、外から tag が増えるとバニラ側の値が黙って動く。
`--inject-tag` は検出器自体が壊れていないことの対照（0 件の沈黙を安全と読まない）。

### 2026-11-05 最終 JAR（アイコン込み）での再検証（統括）

- 対象: `emc-for-eternal-starlight-0.1.0+neoforge-1.21.1.jar` SHA-256 `bef6f8f564f2c5fd6ead61cb6ca043490dda7b6a2484d67e1bdfcf9c8ba80a3a`。
  前回検証時との差は `logoFile` と 64px アイコンの追加のみ（データ JSON は同一）。
- 手順: 複製側 `_work/emc-four-20261105/server-eternalstarlight-1211` で `usePregenerated=false`、
  `debugLogging=true`、既存 `pregenerated_emc.json` を削除し、stdin へ `reload`→`stop`。
- 結果: `Considering file eternalstarlight_emc:pe_custom_conversions/eternalstarlight_emc.json`、
  `Registered 2355 EMC values`（前回記録と同数）。アドオン由来の parse エラー 0。
- runClient は実施しない（2026-11-05 本人裁定「EMC は数値だけなので実機確認は要らない」）。
- 生ログ: `_work/emc-four-20261105/server-eternalstarlight-1211/verify-run-final.log`。

