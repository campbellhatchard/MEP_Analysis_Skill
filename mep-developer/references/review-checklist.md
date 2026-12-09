# Code review checklist for MEP apps

For each finding record: location (subroutine + element ID/description), what happens, impact, platform-native fix, effort (S/M/L), Fact/Inference.

## Performance
- **Repeated lookups.** The same Download / FunctionCall for reference data (carriers, ship methods, UOMs, statuses) runs on every screen entry, page turn, return from a sub-screen or option. Count the trigger points. Fix: fetch once per session or wave into a device table or variables and seek locally; or join the names server-side so one call returns them.
- **Calls inside loops.** A service call or Download per record in a RecordNext loop. Fix: one set-based call (DB view, server logic block, or a list endpoint) then iterate locally.
- **Looping downloads where a DB view would do** (DSI standard says prefer views).
- **Large device tables rebuilt each time** (TableClear + TableBuild on every entry). Fix: build once, refresh on demand.
- **Unbounded fetches** or hard-coded limits (e.g. "first 100") that silently truncate.

## Correctness and data integrity
- **No-data and error paths.** Edges for NoData / return code 2 that loop back to the same element (self-loop) or end the app silently.
- **Device-side allocation or re-allocation** then posting the result: concurrency and integrity risk. Prefer server-side validation/allocation.
- **Missing UOM conversion** between balance UOM and transaction UOM (compare with the pristine's conversion subapp).
- **Display bugs** such as codes shown instead of names on a second page because the lookup only ran for page one.
- **Settings source drift.** Copy reads a config element where pristine now reads a settings table (or the reverse): flag, then decide direction.

## Maintainability
- **Hard-coded literals:** warehouse names/codes, locations, quantities, suffixes, parsing rules from item numbers. Fix: config element, business rule or master data attribute.
- **Inline logic that pristine keeps in a shared subapp/subroutine** (prompt history, item detail assignment). Copies drift from fixes.
- **Dead code:** elements with no incoming edge, orphan subroutine calls, "temporary until X is ready" branches, disabled elements.
- **Direct ERP calls from the device** bypassing the platform's integration layer.
- **Missing standards:** no `RevisionHistory`, no comments, no return-code convention.

## Platform-native improvement options (pick the lightest that works)
1. Config element or business rule for hard-coded values and decisions.
2. Device table cache for reference data; seek instead of re-fetch.
3. DB view or server logic block for joins and set-based validation.
4. Shared subapp for logic repeated across apps; re-adopt the pristine subapp where the copy inlined it.
5. Move allocation and validation server-side; device only captures and confirms.
6. Remove dead branches and temporary code once the replacement exists.

State the trade-off for each: who maintains it, whether it needs a republish, effect on offline use, and testing effort.
