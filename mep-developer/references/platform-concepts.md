# MEP platform concepts (legacy Cloud Inventory era)

## Stack
- **Platform Manager** (web): Admin (users, roles, org units, SSO, AIM sessions, agents, environments, promotion levels, connectors, device replication, printers), Develop (Application Studio, connectors/functions, table registration, device DB tables, app configuration, styles), Monitor (System Monitor, Transaction/Printing/Notification Workbench, Device Tracker).
- **Mobile Client**: HTML5, Android, iOS, Windows Mobile/CE, Windows PC.
- **Gateway** (DSI Cloud Connect): Windows VPN appliance into the customer network, only needed when the ERP/DB/printers are not internet-facing.
- **AIM** (Automated Interface Manager): runs one app on a schedule on the server (headless). Used for integration jobs. Easy to miss because there are no screens.
- **Web API Service**: REST (OAuth 2.0), including DevStudio calls (`GetProjectComponents`, `GetAppItemRefItems`, `GetAppItemRefApps`, `GetPromoPkgBundle`).
- **EPP** (Enterprise Printing Platform): separate label server. Enhancement Engine programs are JavaScript and are custom code by definition.
- Legacy Cloud Inventory is a set of DSI apps (`_CL_*`) on MEP. Some later legacy CI tenants are backed by Nextworld tables and logic blocks (e.g. `ns`-prefixed tables, `nwId` keys) with an MEP mobile front end; service definitions then call Nextworld APIs.
- MEP was also used straight onto ERPs with no CI at all (JDE, SAP, Oracle EBS/Cloud, IFS, NetSuite, Dynamics). Do not classify a whole non-CI estate as "custom" by comparing it with the CI baseline.

## Application Studio items
| Item | Notes |
|---|---|
| ClientApp | Flowchart of source elements. The unit users run and AIM schedules. Only apps are promoted. |
| ClientSubApp | Reusable logic, own variable scope, input/output parameters, return codes. Versioned, not promoted on its own. |
| Include | Copied into the app at publish time. Cannot nest. Changes ripple only on republish. |
| Subroutine | Lives inside an app/subapp/form/wire, shares its variables. Forms use subroutines as event handlers. |
| Form / FormComponent | Visual UI with platform views (Android, HTML5, iOS, Win Desktop, Win Mobile, Telnet, AIM) and event subroutines. |
| WireApp | XML-like rich UI; CI desktop screens. Separately licensed. |
| Mobile client table / device DB table | Fixed-width device table (persists until cleared, shared across apps) / SQLite replicated from a registered table. |
| ServiceDefinition / DataObject | SOAP or REST call and its payload structures. |
| BusinessRule | Decision table outside apps; edit without republishing. |
| ConfigElement | Setting at System / OrgUnit / User level (older tenants: "keyed values"). |
| Repository file, StyleGroup, Project | Supporting items. Projects are mandatory from 9.0. |
| Promotion package | App plus every referenced item at recorded versions. |

## Source element families
- Workflow: Conditional, Select/Case, Variable, Assignment, FunctionCall, CallBusinessRule/Form/Subroutine/SubApp/Wire, Include, ExitSubroutine, Output.
- User interaction: InputField, ListRecords, Menu, MessageBox/DialogBox, Screen, SignatureCapture, CaptureImage.
- Data: Download (SELECT on a registered table with a WHERE and substitution markers), SQL statement, RecordSeek/Next/Mark/Count/Update, TableBuild/Clear/RecordAdd, replicate local DB, CSV import/export.
- Objects: ObjectReference + AddToObject build a payload for a service definition or data object.
- System: custom-api, device printing, location capture, shell command, external application, file ops.
- Communications: send email/file, get file, send notification, transmit main queue.

## Lifecycle
- Items are edited only at Develop. Check-in increments the version; only checked-in items can be promoted. History records Create, Check-in, Promote, Upload, Rollback with user and time. Uploads keep source version numbers, so versions jump.
- Promotion levels (e.g. Develop -> Stage -> Production). A promoted app is a frozen copy with sub-items embedded. Only the top level is live.
- Apps bind to ERP environments; tables and functions are registered per environment.
- Roles grant apps per promotion level. CI also has its own WMS Role Administration screen list.

## DSI development conventions (useful to spot non-DSI code)
- Pristine object = ID starts with `_`. A naming rule, not a stored flag. CI standard objects use `_CL_` (`_CL_FST_*` mobile, `_CL_MGT_*`/`_CL_MT_*` desktop, `_CL_FA_*` field apps, `_CL_NS_*` NetSuite AIM jobs).
- Main flow is a short list of subapp/subroutine calls; declarations below. Mandatory subroutines by standard: `RevisionHistory`, `Variables`, `InitializeVars`, `ExitApp`. `RevisionHistory` and Comment elements often carry the change log.
- Element IDs max 20 chars with type prefixes: `f_` input, `v_` variable, `s_` screen, `d_` download, `p_` parameter. Variables in capitals with type prefixes (`V_D_`, `V_N_`). Form controls `TXT`, `LBL`, `BTN` + camel case. Subroutines numbered by purpose (`A100_`, `A200_`).
- Return codes: 1 = warning, 2 = error. F3 = exit/back, F4 = search.
- Text IDs 1-49,999 are DSI; 50,000-99,999 are customer-written.
- Prefer DB views over looping through downloads. Field type/length on inputs must match the ERP API parameter.

## Integration surface
- Connectors with registered functions: JDE E1 XML/Web, SAP .NET (BAPIs), Oracle Procedure (PL/SQL), Oracle/NetSuite via Web Services (RESTlets as service definitions), IFS, Dynamics, Lawson.
- Customisation can also live on the ERP side: DSI schemas and PL/SQL (EBS, IFS), SAP BAPI wrappers, NetSuite RESTlet bundle, JDE functions.
- Request types: Download, Output, SQL, API. Best practice is writing to the ERP only through its APIs; direct table writes and async flows are risk flags.
- Transaction log (`dsiTransactionLog`) records app ID/version, connector and function per transaction: the best usage evidence when available. Reads are not logged.
