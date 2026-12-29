# Prerequisites

| Item | Check | Usual owner |
|---|---|---|
| EnterpriseOne XML Connector licence | Admin > Licensing: quantity above 0, end date after go-live | Vendor licensing |
| JDE test environment | Reachable, with test orders, items and stock | JDE administrator |
| Gateway | Needed when JDE is not reachable from the internet | Platform and network administrators |
| Connector set-up | Host, port, environment, timeout; credentials typed by the administrator | Platform administrator |
| Database connection string | Can read the JDE tables, for each MEP environment | JDE database administrator |
| DSI objects inside JDE | Functions named ND3N* and tables named FD3N* look vendor-supplied. Confirm with DSI and install them in JDE; registration does not create them | JDE administrator and vendor |
| JDE set-up behind the answers | Program versions, order activity rules, next statuses, document types, reason codes | JDE analyst |
| Print server | Address and credentials, label templates | Platform administrator |
| Sites and users | Lists for settings that differ by site or user | Customer |

The XML Connector calls JDE business functions and needs them registered. Media attachments use service definitions with their own web service settings and credentials.
