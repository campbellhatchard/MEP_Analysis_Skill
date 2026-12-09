# Reading apps from a live tenant (App Studio JSON)

The user signs in to Platform Manager / App Studio in a browser you can drive. You run read-only `fetch` GETs from the page (same origin, their session).

## Endpoints (relative to the tenant host)
| Purpose | GET |
|---|---|
| ClientApp / SubApp elements | `/Develop/AppEditor/GetComponents/<ID>?appType=ClientApp` or `appType=ClientSubApp` |
| Form elements | `/Develop/Form/GetComponents/<ID>?appType=Form` |
| Service definition | `/Develop/ServiceDefinitionEditor/GetComponents?id=<ID>&appType=ServiceDefinition` |
| Library list | the Library page grid (`/Develop/Library`); versions per promotion level are shown there |

Not useful: `/Develop/LibraryContextMenu/Download` (encrypted package). History may return 500 when called by script; ask the user to open History in the UI and read the copy's base version and check-in comments.

## Element model
`response.FlowChartItems.elements[]`, one per element:
- `ID`: element ID. **Survives a copy**, so diff by it.
- `Type`: e.g. Subroutine, Assignment, ConditionalIf, Select, CallSubroutine, CallSubApp, CallForm, FunctionCall, ObjectReference, AddToObject, Download, RecordSeek, RecordNext, RecordMark, RecordCount, RecordUpdate, TableBuild, TableClear, TableRecordAdd, Variable, Include, DialogBox, InputField, ListRecords, ExitSubroutine.
- `ScriptElement`: the properties. `ParentFlowChartId` = the subroutine/event the element belongs to. `Description` is the label the developer gave it.
- `ConnectingLines[]`: outgoing edges. `Text` or `Name` = branch label (True/False/NoData/return code/case value), `EndingElementID` = target.

Reading tips:
- `FunctionCall.FunctionName` = the service definition (or registered function) called.
- `AddToObject` shows payload fields and, on Nextworld-backed tenants, logic block names.
- `Download` shows the table and WHERE clause; `TableBuild`/`TableRecordAdd` show device tables.
- Ignore layout keys (Left, Top, Width, Height, SVG, connector objects) when comparing.

## Shell apps
Mobile ClientApps are often Start -> CallForm(same ID) -> Exit. Read the Form. Check each item's version per promotion level separately; a Form list may show one version only.

## Getting results out of the browser
Fetching to a localhost listener and blob downloads can be blocked by the browser host. Reliable pattern:
1. Process in-page and keep results on `window` (e.g. `window.__mep`).
2. Read back in chunks of ~20-40 KB (`window.__mep.slice(i, i+N)` or a JSON string substring) through the JavaScript tool.
3. Save the assembled output in your own workspace.

## Safety
GET only. Do not click Check Out, Check In, Promote, Upload, Delete or Run. Do not open user/password admin pages unless asked.
