# Main-mod source policy

The authoritative baseline is Steam Workshop item 2852724610, version 4.0.7 from 8 December 2026, manifest 6537772716110176026. The SHA-256 of arkhan_the_black_expanded.pack is feea858af2033b86be0d59b6b4aa13a1c337e5e4ceca03e4a77fa12b7fff54e4. Use all 722 game files with only the Old World starting-centre fix in src/script/campaign/mod/arkhan_land_of_the_dead.lua. Exclude the three RPFM editor metadata entries. See docs/main_pack_baseline.json for the inventory and hashes.

Preserve native LOC and both ColourRGB DB fragments. The other 203 DB fragments are schema-aware TSV exports. The Workshop pack already contains the corrected hidden Nehekhara skill key.

Keep the standalone Black Coach and Coven Throne units removed. Preserve the Lahmian Lord's Coven Throne mount.

Run `python .github/scripts/check_main_inventory.py` from the repository root to detect missing, duplicate or reintroduced paths. Update the approved inventory only for a new user-designated basis or an explicitly authorised file addition/removal. Old artwork, DB fragments and scripts missing from this baseline must not be restored because they remain in Git history.

- Use this baseline and subsequent explicitly authorised changes. Do not merge or restore entries, rows, assets or scripts from earlier uploaded versions.
- When syncing a user-supplied replacement baseline, reflect removals as well as additions and edits. Earlier files may be compared to describe the diff, but must not supply missing content.
- The main game sources are under `src/`, with game folders `animations`, `db`, `script`, `text`, `ui`, `variantmeshes` and `vfx`. Pack paths are relative to `src/`; never include the `src/` prefix inside a pack. Keep repository tooling, documentation and separate `submods` outside a main-pack replacement unless the user requests changes to them.
- Preserve the supplied data and gameplay keys. Export DB/LOC resources through compatible schema-aware tooling, retain native files where required, and verify that rebuilding preserves the supplied values and newline semantics.
- Do not end newly created DB fragment filenames in numbers.
- Verify the main pack's complete game-file inventory against its authoritative source; do not preserve extra game files merely because they existed in an older repository revision.

## Branch policy

- Use the repository's default branch (main) for direct commits, or submit changes through pull requests targeting the default branch. Do not continue committing to develop unless the user explicitly requests it.

## Submod layout

- Each submod stores game files in `submods/<name>/src/`. Keep build scripts, documentation and Workshop metadata in the submod root. Build packs relative to that submod's `src/`, without including the `src/` prefix in internal paths.
