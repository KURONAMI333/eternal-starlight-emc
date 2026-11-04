# §6 検証 — EMC for Eternal Starlight 0.1.0

2026-11-05、検証用 server の複製 `_work/emc-four-20261105/server-eternalstarlight-1211/`
（port 25613）で実施。共有の検証用 server（`_research/v1211-hosts/server/`）は編集していない。
ホスト Eternal Starlight + ProjectE + 本アドオン jar を複製の `mods/` に入れ、
headless dedicated server を stdin へ `reload` → `stop` を流して起動した。
実機確認（runClient）は依頼の禁止により未実施。

## 環境

| | 1.21.1 NeoForge |
|---|---|
| 追加した jar | `emc-for-eternal-starlight-0.1.0+neoforge-1.21.1.jar`（4588 B、SHA-256 `227c8535d9cd32a06820fe9f19885a4602b71baad76ac8f18f7b477b268b01c6`） |
| ホスト | `eternalstarlight-0.9.1+1.21.1+neoforge.jar`（`version="0.9.1+1.21.1+neoforge"`） |
| ProjectE | `ProjectE-1.21.1-PE1.1.0.jar` |
| 依存修正 | なし。`neoforge.mods.toml` の `eternal_starlight` 依存 `[0.9.1,)` はホストの生 version `0.9.1+1.21.1+neoforge` の先頭トークン `0.9.1`（Maven ハイフン比較）と一致し、起動した |

1.21.1 の PE1.1.0 は `OnDatapackSyncEvent`（参加または `/reload`）でしか EMC を計算
しない。headless server では `reload` を stdin へ流した（RCON 不要）。複製側の
`config/ProjectE/common.toml` で `debugLogging = true` を有効化して `Considering file`
行を確認した（共有側は未変更）。

## 結果

parse エラー0・値の登録を確認した。

- `Consider file` 行: `[Server thread/INFO] [mo.pr.PECore/]: Considering file eternalstarlight_emc:pe_custom_conversions/eternalstarlight_emc.json, ID eternalstarlight_emc:eternalstarlight_emc` を確認済み。
- `PECore` の parse/ERROR は0。`Registered 2213 EMC values.`。`eternalstarlight_emc` の id 不在警告なし。
- `EMC Exploit` は6件: 3件は vanilla 既存（gold nugget、diorite+cobblestone→andesite、iron nugget）で、残り3件は VALUE_DECISION.md の rule 8（`c:mushrooms` tag member の red/brown mushroom 16→32、タグ member の派生で既知）と rule 10（`velvetumoss_ball` 32=32 の no-print equality case）。ホストの増殖経路は無い。
- 別ログの対照（run4 = `/tmp/es_server_run4.log`、run-with-add-on と baseline）: add-on 無しでは vanilla 3件のみ。add-on 入りでは +3件（上記の3件）だけが増え、他の nova 警告は 0-vs-baseline 同一。`Existing values changed` の class は無い（値の追加のみで、vanilla 値は下がっていない）。

- `emc_survey.py --verify-values`: 「251 host id 参照中 0 件が不在」（PRIM 等の台帳再計算と整合）。
- `emc_lint.py`: A=0。B=206（composter_leak 152 は rule 5 の "undecided" property、split-recipe 49 は stonecutting 1→2 / bale 1→9 の accepted class、variant-pair 1 は carved/lunaris_cactus_fruit の Hexerei waxed pair と同じ accepted reasoning、zero-floor 4 は slab 1/2 の意図通り。VALUE_DECISION.md rule 3/6/7/8/10 で受理）。

## mappingdump の代表値照合について

Hexerei 1.21.1 の VERIFY と同じく、1.21.1 PE1.1.0 では通常の mappingdump（`config/ProjectE/mappingdump.json`）が出力されず、Hexerei の mappingdump 照合は 1.20.1 側でのみ実績だった。今回も 1.21.1 側では `custom_emc.json` （空）しか出ず、代表値の確照合は `emc_survey.py --verify-values` の不在0件と `generate_emc.py --check` の `ok: 251 NeoForge ids`、および Considering file の読込を根拠にする。

### 検証終了条件の値（再現者向け要約）

```
(luv: run.sh nogui, stdin reload)
  Considering file eternalstarlight_emc:pe_custom_conversions/eternalstarlight_emc.json
  Registered 2213 EMC values
  PECore ERROR / parse error 0
  EMC Exploit 6 (3 vanilla + 2 rule-8 mushroom tag + 1 rule-10 equality)
```

### 共有側への変更（無いことの確認）

- `_research/v1211-hosts/server/` は変更していない。`debugLogging` と `dumpToFile` の TRUE 化は複製側のみ。
