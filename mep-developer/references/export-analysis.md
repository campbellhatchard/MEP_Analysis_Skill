# Assessing a tenant export (MEP 9.x / CI 2022.1 layout)

Work on a copy. Never print password fields from user files.

## Layout
| Path | What it gives |
|---|---|
| `AppData/dsicfgApps.xml` | Apps per promotion level (Develop/Stage/Production) with version |
| `AppData/<TypeFolder>/<ID>.xml` (root `History`) | Every version per promotion level with action (Upload / Check-in / Promote), user, datetime, comment (often ticket IDs), project, and `<Ref>` dependencies. The Production block's refs = the full dependency closure of the live app. |
| `AppData/<TypeFolder>/<ID>+<ver>.<ext>` | The item itself, XML |
| `UserDefined/dsicfgUserDefinedText_en.xml` | Text IDs and wording (50,000+ = customer) |
| `dsicfgRoles.xml` | Roles -> apps per promotion level |
| `dsicfgUsers.xml` | Users, roles, last logon, logon app. **Contains password fields: never output them.** |
| `dsicfgAutomatedInterface.xml` | AIM sessions (app, promotion level, last run) |
| `NavigationLinks_Production_Production.json` | Desktop menu |
| `CloudInventoryNavigationLinks.json` | CI mobile menu |

Type folders: ClientApps, ClientSubApps, Forms, Includes, ServiceDefinitions, Tables, WireApps, FormComponents, DataObjects, BusinessRules, StyleGroups, Files.

## Method
1. List Production apps from `dsicfgApps.xml`.
2. For each app and each ref in its Production closure, read History and classify the version used:
   - Check-in in this tenant -> edited locally.
   - Upload from a DSI package (project name matches the release/hotfix package pattern, e.g. `<year>_<rel>_GA`, `QFE*`, standard forms packages) -> pristine.
   - Upload from a non-DSI package of a `_` item -> suspect out-of-band patch.
3. Classify the app (see `classification-rules.md`) and find its DSI original for copies.
4. Usage evidence: roles granting it at Production (with active users and users logged on in the last 90 days), desktop and mobile menu entries, AIM sessions, logon apps, transaction log if exported. No evidence -> "promoted only", a retire candidate, not an automatic rebuild.
5. Output one row per Production app: classification, DSI original, versions, check-ins in tenant, first check-in, usage and evidence, custom dependencies, suspect dependencies, change-log comments.

`scripts/analyze_export.py <export_dir> <out_dir>` does steps 1-5 and writes `production_apps.csv/json`. Tune `DSI_PKG`, `TWIN_OVERRIDES` and `copy_candidates()` to the tenant.

## Gotchas
- DSI ships some non-underscore items; judge by history, not by name alone.
- Local check-ins on framework temp tables (e.g. `_T_ADCF_TEMP_TABLE`, `_T_ADCF_DD*`) are framework noise, not app modification.
- A menu-routing hook (e.g. a "run custom mobile app" subapp) can redirect standard menu entries to custom apps; check it before calling a standard app "in use".
- No transaction log in most exports, so usage is roles + menus + AIM + logon apps.
