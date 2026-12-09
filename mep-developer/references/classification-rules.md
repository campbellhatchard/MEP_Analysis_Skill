# Classification rules

## Per app
| Class | Evidence |
|---|---|
| DSI app, pristine | `_` ID, only uploads from DSI packages, no custom deps |
| DSI app edited in place | `_` ID with Check-in actions in the tenant, or version above the shipped one |
| DSI app calling customer-edited items | pristine app whose closure includes locally checked-in items |
| DSI app using patched DSI items | closure includes `_` items uploaded from non-DSI packages |
| Custom copy of DSI app | non-`_` ID mirroring a `_` item (CUST_ prefix, dropped underscore, same element IDs) |
| Net-new custom app | non-`_` ID with no DSI twin |
| Baseline/App Store app | DSI app meant to be customised (IFS, JDE, Oracle Cloud, SAP, NetSuite baseline packs); judge by history |
| Integration job | run by an AIM session |
| Test / scratch | Z*, TEST in name, no usage |

## Soft signals
- Text IDs 50,000-99,999 -> customer-written strings.
- Naming outside DSI conventions (no `f_/v_/s_/d_/p_` prefixes, no `A###_` subroutines, no `RevisionHistory`) -> partner or customer code.
- Element IDs identical to a `_` item -> copy, even if renamed.
- Keyed values or DCLink-converted text -> older tenant, higher risk.
- Develop version ahead of Production -> unreleased work in progress; ask whether it moves.

## Live (in scope) vs retire
In scope = promoted to the top level AND (role-assigned OR on a menu OR AIM OR logon app OR in the transaction log). Everything else is a retire candidate to confirm with the customer.

## Beyond apps (scope lines of their own)
Integrations (connectors, registered functions/tables, service definitions, AIM), ERP-side DSI objects, business rules, config elements and overrides, extended data models (custom fields), device tables and replication, EPP labels, data dictionaries and Enhancement Engine programs, Communication Agent file/signature drop folders, WebView/Open File hosts.
