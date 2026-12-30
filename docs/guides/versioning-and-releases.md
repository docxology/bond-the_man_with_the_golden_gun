# Versioning and releases

`bond-the_man_with_the_golden_gun` uses calendar versions (`YYYY.MM.DD[.N]`) for new development.
The development version is `2026.12.30`. Align the package metadata, runtime,
citation, catalog and manuscript version with the planned changelog heading.
Keep the original manuscript date. Add the actual release date to the
citation and changelog only on release. Preserve the existing release notes,
dependency pins and archive permissions.

Before release: regenerate derived docs, run tests, add release notes under
`docs/releases/`, and tag only with maintainer authorization. Never move or
delete tags or minted DOIs.
