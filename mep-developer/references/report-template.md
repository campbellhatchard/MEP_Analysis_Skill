# Report template: app review / customisation analysis

Keep the body readable for a functional audience; element detail goes in appendices.

1. **Summary** (5-8 lines): what the app does, how far it departs from standard, top risks, recommendation.
2. **Scope and sources**: tenant (or "export dated ..."), promotion level, app IDs and versions compared, what was read, what could not be read.
3. **What the app does**: numbered steps as the user experiences them. Mark each step Standard / Changed / New.
4. **Customisations**: functional change list, each with the subroutines involved.
5. **Direction unclear**: differences that may be the pristine moving on since the copy.
6. **Bill of materials**: subapps, forms, service definitions, logic blocks, device tables, config elements, text IDs, custom fields, hard-coded values, dead code.
7. **Data and integration**: what is fetched, how often, from where; what is written and how (API sync/async, direct writes).
8. **Review findings**: from `review-checklist.md`, ranked by impact.
9. **Improvement options**: platform-native fixes with effort and trade-offs.
10. **Upgrade implications**: capability -> standard / config / extension / rebuild, size band, risks.
11. **Open checks**: what someone must confirm (History base version, logic block source, text wording, Production = Develop?).
12. **Method**: endpoints and steps used, read-only statement.

Tag claims Fact / Inference / Unverified. Do not include passwords, personal data or credentials.
