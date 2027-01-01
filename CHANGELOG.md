# Changelog

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.1 — incremental checkpoint

- Updated STATUS.md to accurately reflect that all 4 planned features are complete and all 9 tests pass
- Resolved misleading "No configured provider completed this phase (exit 1)" status message

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.1 — incremental checkpoint

- Added URL format validation to `skills/extract-design-md/scripts/extract_from_url.py`: URLs must now start with `http://` or `https://`. Invalid URLs receive a clear error message instead of a cryptic API failure.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

- Added $defs to outputSchema in upload_design_md; ScreenInstance schema now resolvable within schema. Added `tests/schema_defs_test.py`.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

- Fixed `manage-design-system/SKILL.md` upload command to reference the real
  script location (`skills/upload-to-stitch/scripts/upload_to_stitch.py`) via
  `${CLAUDE_PLUGIN_ROOT}` or a repo-relative path; added `tests/upload_path_test.py`.

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
