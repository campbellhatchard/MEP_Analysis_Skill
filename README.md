# MEP Developer skill

A Claude skill for working as a senior developer on legacy **Mobile Enterprise Platform (MEP)** and legacy **Cloud Inventory** (2017.6-2022.1) apps: reading what an app does, diffing a custom copy against its pristine original, assessing a tenant export for custom apps, reviewing apps for structure and performance, and writing it up for an upgrade.

## Layout
```
mep-developer/
  SKILL.md                         workflows, ground rules, output standards
  references/
    platform-concepts.md           stack, item types, source elements, lifecycle, DSI conventions
    live-tenant-api.md             App Studio JSON endpoints, element model, getting data out of the browser
    export-analysis.md             reading a tenant export (apps, history, roles, menus, AIM)
    classification-rules.md        pristine / edited / copy / net-new / live vs retire
    review-checklist.md            performance, correctness and maintainability checks + native fixes
    report-template.md             structure for a customisation or review report
    packages.md                    what a .package holds, install order, device tables
    configuration.md               settings model, proving a setting works, saving and reading back
    publishing.md                  publish errors by cause, ERP registration prerequisites
  scripts/
    mep_flow_extract.js            browser-console extractor: load, summary, render, diff, chunked read-out
    analyze_export.py              classify Production apps in an export -> CSV/JSON
    read_packages.py               inventory packages and settings without installing them
    mep_config_usage.js            which settings the logic uses, ignores or tests wrongly (read-only)
    mep_config_apply.js            read and save configuration values (writes to the tenant)
    publish_errors.py              group Publish Results errors by cause
    mep_dependencies.js            tables and functions each app needs, against what is registered (read-only)
mep-jde-implementation/            separate skill: JD Edwards EnterpriseOne base apps, from discovery to publish
```

## Install
Copy the `mep-developer` folder into your skills directory (for Claude Code, `~/.claude/skills/`), or upload it as a skill in Claude.

## Status and limits
- Built from DSI docs (CI 2022.1, MEP 26.1, EPP 10.3), MEP training courses 100/102/105/160/201/310/311, and hands-on reads of real tenants. No customer data is included.
- `analyze_export.py` was used on a real CI 2022.1 export (in an earlier customer-specific form) and smoke-tested in this generic form on a synthetic export.
- `mepDiff` in `mep_flow_extract.js` was used on a live tenant. `mepLoad`, `mepSummary` and `mepRender` are generalised from that session and have not yet been re-run live; the property names they read for call targets and tables may need adjusting per tenant.
- `read_packages.py`, `mep_config_apply.js`, `mep_config_usage.js` and `mep_dependencies.js` were run against a real release and a MEP 26.2 sandbox (December 2026). `publish_errors.py` was tested on sample lines in the real message format.
- Not covered yet: registering tables and functions against a live ERP, mapping legacy capabilities to the **current** Cloud Inventory platform (no current-platform baseline in the skill), EPP label estate analysis beyond the checklist, and MEP 7.x/8.x tenants.
