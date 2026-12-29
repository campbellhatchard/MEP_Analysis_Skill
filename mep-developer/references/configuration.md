# Configuration elements

## Model
- **Level:** SystemOnly, OrganizationalUnit or User. Lower levels need a list of sites or users from the customer.
- **Per environment:** if yes, each environment has its own value. If no, the single "all environments" value changes Production too.
- **Per app:** if yes, an app can override the global value.
- **Values are formulas.** Text is stored with quotes (`"Y"`). Titles can be `Text(<id>)` and files `RepositoryFile("<name>")`.
- Switches store whatever their on and off values say: `1`/`0`, `Y`/`N`, sometimes inverted. Read the options; do not guess from the name.

## Prove that a setting works
The apps call `GetConfigValue("NAME","fallback")`, usually into a variable, and test the variable later. Common faults:

| Fault | How to find it | Effect |
|---|---|---|
| Declared, never used | `cfgUsage()`: element has `declaredOnly` entries and an empty `usedIn` | The setting does nothing |
| Compared with a value it never stores | `cfgMismatch(config)` | The choice is ignored in that branch |
| Read but not installed | used name missing from the catalogue | The fallback always applies |
| Description belongs to another element | compare name, description and use | Misleads whoever configures it |

Trace every form **and** every subapp it calls before calling a setting unused. An app can test the same setting correctly in one place and wrongly in another, so report the app and the expression. This is static reading: say so.

## Save and verify
`scripts/mep_config_apply.js` gives `cfgRead` and `cfgSave`.
1. Read the tabs once to learn which tab holds each element.
2. Save one tab at a time, passing the environment.
3. Success is the alert "Config values saved". Then read back and compare every value.
4. Report counts: intended, saved, read back, different.

Never put credentials in scripts, answer files or chat. Hand the administrator a list of the elements to type in.

## Turning settings into questions for a customer
- Ask about the operation, not the setting: "Can people receive more than was ordered?"
- Give each option its effect on what the user sees, and show the shipped value.
- Ask only about settings that act, and only for the chosen apps. Collect unsupported needs separately as development requests.
- Record element, value, shipped value, level, per-environment and per-app in the answer file so it can be applied without interpretation.
