# Known issues, release 2026.2.003

Read from the installed logic, not seen on a running app. Recheck each release with `mep-developer/scripts/mep_config_usage.js` (`cfgMismatch`). Tell the customer the choice is saved but may have no effect in the apps listed until the app is corrected.

## Settings compared with a value they never store
All store "1" or "0".

| Setting | Wrong value checked | Wrong value only | Wrong in some steps |
|---|---|---|---|
| LPN_PromptToLocation | On | LPN PO Receipt | |
| LPN_ProcessingFlag | On | LPN Inventory Issues | LPN PO Receipt, Cycle Count, Reclassification, Customer Returns |
| LPN_ShowLPNMenu | On | LPN Inventory Transfer, Positive Adjustment, Work Order Reversals | LPN Receipt Routing |
| LPN_ParentLPNFlag | On | LPN Inventory Transfer, Work Order Reversals | |
| LPN_ConfirmCreateParent | On | LPN Work Order Completion | |
| LPN_AutoGenLPN | On | | LPN PO Receipt, Customer Returns |
| LPN_CycleCountByParentLPN | On | | LPN Cycle Count |
| LPN_JDEProcess | Y | Serial search, plate quantity by location (shared lookups) | LPN Inventory Transfer, plate item lookup, count plate prompt |
| APP_List_Return_To_Prompt | Y | Kanban Check In, Kanban Check Out | |

LPN_AllowParentChildLPN looks like a fault but is not: the value is converted before it is compared.

## Settings no app acts on
Never promise these. The questionnaire offers them as development requests.
JDE_XREF_LOOKUP, JDE_BARCODE_PARSE, JDE_BARCODE_SEP, JDE_INQDISPLAY, JDE_WI_AV_CHK_TYPE, JDE_IT_FROM_BP, JDE_PICK_SELECT_LIST, APP_Cost_Formatting, JDE_PRICE_DECIMALS, LPN_AllowFullLPNProcessing, LPN_PromptToLPN, LPN_PromptFromLocation, LPN_ChildLPNFormat, JDE_PO_RT_TYPE, JDE_PO_RT_CODE, JDE_MFG_WO_VERSION, JDE_RMA_ORDERSTATUS, JDE_MEDIA_POHDR_OBJ_FORM_ID, JDE_MEDIA_PODTL_OBJ_FORM_ID.

## Other
- The apps read JDE_REASON_CODE and JDE_MFG_SHIFT_CODE, which the packages do not contain, so the built-in fallback applies.
- LPN_ShowAddToLPNMessage and LPN_AllowRemoveItemDetail read backwards. Word them by outcome.
- JDE_PO_NXTR_2 and JDE_PO_NXTR_3 both ship as 400. Confirm the receiving statuses.
- USER_DATE_MASK ships as MM/DD/YYYY while the apps fall back to MM/DD/Y4. Not verified which works.
- The overview PDFs name settings the packages do not contain. Follow the packages.
