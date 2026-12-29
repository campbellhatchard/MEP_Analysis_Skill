# Apply an answer file

Schema `ci-mep-jde-config-answers`, version 1.

| Key | Use |
|---|---|
| `release` | Stop if it differs from the installed release |
| `apps[]` | `id`, `title`, `customTitle`, `helpFile` |
| `settings[]` | `element`, `value`, `shippedValue`, `changed`, `level`, `perEnvironment`, `perApp`, `question` |
| `answers[]` | Wording, notes, `exceptions` by site, user or app, `implementationNote` for known issues |
| `openItems`, `developmentRequests` | Report back. Do not configure |
| `enteredByAdministrator` | Names only. Hand to the administrator |

## Steps
1. Validate: schema, release, every element exists, every value is one the element can store. List open items and exceptions first.
2. Confirm host and environment with the user.
3. Load `scripts/mep_config_apply.js` in the Library page. Run `cfgRead('*Globals', [0..N])` to learn each element's tab, in small batches, and keep the result as the before picture.
4. Save globals: compare with the current value, not only the `changed` flag, because the tenant may no longer hold shipped values. Values go in as formulas: `'"Y"'`.
5. Save each app: title and help on tab 0. A plain title needs quotes; `Text(...)` and `RepositoryFile(...)` do not. Per-app settings such as transaction explanation, reason code and cost were on tab 16 in 26.2; check with `cfgRead`.
6. Exceptions are free text. Turn each into a site, user or app value only after confirming who it covers.
7. Read everything back. Report intended, saved, matching and different, plus what was left for people to do.

Applying a file does not clear earlier values from apps the file does not cover. In a reused sandbox, list the differences from shipped values.
