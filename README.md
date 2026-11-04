# EMC for Eternal Starlight

ProjectE EMC values for Eternal Starlight's starlight crystals, deepsilver and
unrealium metals, void and nightfall stones, crystal plants and the loot-only
trinkets: blue and red starlight shards, starcore, unrealium ingots, saltpeter
powder, grimstone, voidstone and radianite, the crinoa vine and its bale, moon
mushrooms, and the music discs. The three wood families' logs, planks and
leaves come through vanilla's log/plank tags and need no entry here; from the
values this add-on writes, ProjectE derives the crafted blocks, stairs, slabs
and the music discs' containers on its own.

Requires ProjectE 1.1.0+ and Eternal Starlight 0.9.1+ on NeoForge 1.21.1.
Download: CurseForge or the GitHub Releases page.
Bugs and questions: comment on the CurseForge page, or DM [@kuronami333 on X](https://x.com/kuronami333).

- Value table and reasons: `tools/generate_emc.py`; rules and checks: `VALUE_DECISION.md`.
- Store text: `_docs/STORE_BODY_EN.md`, `_docs/STORE_SUMMARY_EN.txt`.
- Verification: `_docs/VERIFY.md`.

## What it does

Most of what Eternal Starlight adds is mined, grown or looted rather than
crafted: starlight shards in crystal clusters, deepsilver and unrealium in
their ores, voidstone and radianite as smelted stone, crinoa vines that only
grow. ProjectE cannot price any of those, so they read as 0 EMC.

This mod writes the values that cannot be derived (251 hand-set values, priced
against the vanilla bands they stand in for: prismarine shards for starlight
shards, amethyst for thioquartz, iron bands for the smelted metals, sweet
berries for crinoa). Everything crafted from them is derived by ProjectE. The
crystal clusters, smithing templates and the `?`-class loot with no price
evidence are deliberately left out. See `VALUE_DECISION.md`.

## Build

```bash
python3 tools/generate_emc.py       # writes the JSON from the table
./gradlew build --no-build-cache    # build/libs/emc-for-eternal-starlight-0.1.0+neoforge-1.21.1.jar
```

## License

All Rights Reserved; free to include in any modpack. See `LICENSE`.
Eternal Starlight is made by leolezury and contributors; ProjectE is made by sinkillerj and contributors.
