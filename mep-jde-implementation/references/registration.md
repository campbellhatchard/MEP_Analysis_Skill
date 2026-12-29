# Registering JDE tables and functions

Traced from the installed logic of release 2026.2.003, all 49 apps: **38 JDE tables** and **33 functions** in total. `registration.json` has the same list in machine form, plus device tables and service definitions. For another release or a customised app, rerun `scripts/mep_dependencies.js` (`depLoad`, then `depFor(appId)`).

**Checked:** for Inventory Inquiry the trace gave exactly the 7 tables and 2 functions named in its publish errors. The other apps have been traced, not published. **Not done yet:** registering against a live JDE system. Follow the screens, then correct this page.

## Order
1. Connector licensed and set up, gateway if needed, database connection string saved. An administrator types the credentials.
2. Combine the lists of the apps in scope (`apps` in the answer file).
3. Check what is already registered in the environment (`depLoad` reads the registered tables).
4. Develop > Table Registration > Register New Table. Pick the connection string first, then the tables. Repeat per environment.
5. Register the functions through the JDE connector. If one cannot be found, the vendor's JDE objects (`dcLINK*`, `ND3N*`) are probably not installed in that JDE environment: that is a JDE administrator task.
6. Publish Inventory Inquiry first, then the rest.

FD3N920 is a vendor table whose definition came with the packages; confirm it exists in the JDE database. The LP_ tables and REPRINT_LABELS live on the device: see `install.md`.

EPP_SendLabel (labels) and MediaObjectGet / MediaObjectGetList (PO approval attachments) are web service definitions that need an address and sign-in typed by an administrator.

## Functions used by most apps
FormatLocation, GetQuantityAvailable. License plate apps also use GetDistributedNextNumber.

## Per app

| App | JDE tables | Functions |
|---|---|---|
| Inventory Inquiry | F0006 F4100 F41001 F4101 F4102 F41021 F4108 | FormatLocation GetQuantityAvailable |
| Purchase Order Receipt | F0005 F0006 F0101 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4301 F43090 F43091 F4311 | FormatLocation GetQuantityAvailable LotNumberAssignByProcessType dcLINKPurchaseOrderReceipts |
| Cycle Count | F0005 F0006 F41001 F41002 F4101 F4102 F41021 F4108 F4140 F4141 | FormatLocation GetQuantityAvailable dcLINKCycleCountEntry |
| Fixed Asset Count | F0006 F0101 F1201 | dcLINKFixedAssetsConfirm |
| Fixed Asset Disposal | F0005 F0006 F0101 F1201 | dcLINKFixedAssetInformation |
| Inventory Adjustment, Positive | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 | FormatLocation GetQuantityAvailable dcLINKInventoryActivity |
| Fixed Asset Transfer | F0006 F0101 F1201 | dcLINKFixedAssetLocationTransfer |
| Cycle Count, Non Directed | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4140 F4141 | FormatLocation GetQuantityAvailable dcLINKCycleCountEntry |
| Fixed Asset Inquiry | F0006 F0101 F1201 | none |
| Fixed Asset Create | F0005 F0006 F0101 F0901 F1201 | dcLINKFixedAssetInformation |
| Fixed Asset Change Owner | F0006 F0101 F1201 | dcLINKFixedAssetInformation |
| Lot Status Update | F0005 F0006 F4100 F41001 F4101 F4102 F41021 F4108 | FormatLocation dcLINKLotStatusUpdate dcLINKLotStatusUpdateF4108 |
| Inventory Adjustment, Negative | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 | FormatLocation GetQuantityAvailable dcLINKInventoryActivity |
| Inventory Reclassification | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 | FormatLocation GetNextUniqueKeyID GetQuantityAvailable dcLINKInventoryReclassification |
| Receipt Routing | F0005 F0006 F0101 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4301 F43091 F43092 F4311 F43121 | FormatLocation GetQuantityAvailable GetUDCDescriptionAllLanguages dcLINKReceiptRouting |
| Inventory Cart Transfer | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 | FormatLocation GetQuantityAvailable dcLINKInventoryTransfers |
| Inventory Issues | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 | FormatLocation GetQuantityAvailable dcLINKInventoryActivity |
| Pick Confirmation | F0005 F0006 F0101 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4211 | FormatLocation GetQuantityAvailable dcLINKShipmentConfirmation |
| Inventory Transfer | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 | FormatLocation GetQuantityAvailable dcLINKInventoryTransfers |
| Kanban Check In | F0006 F3016 F30161 F41001 F4101 F4102 | FormatLocation dcLINKKanbanProcessing |
| Ship Confirmation | F0006 F0101 F4211 | dcLINKShipmentConfirmation |
| Kanban Check Out | F0006 F3016 F30161 F41001 F4101 F4102 | FormatLocation dcLINKKanbanProcessing |
| Work Order Parts Inquiry | F0006 F3111 F41001 F4101 F4102 F41021 F4108 F4801 | FormatLocation GetQuantityAvailable |
| Work Order Completion | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4801 | FormatLocation GetQuantityAvailable ND3N1114 |
| Purchase Order Approval | F0006 F0013 F00165 F0101 F4301 F4311 F4318 F9210 FD3N4382 | dcLINKInterfaceMOBLEF98MOQUE dcLINKInterfacePOApproval dcLINKMBL_POAPPROVAL_VIEWTOFILE dcLINKMOLongText |
| Work Order Time Entry | F0006 F3112 F4801 | dcLINKWOEmployeeTimeEntry |
| Warehouse Confirmation | F0005 F0006 F0101 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4611 | FormatLocation GetQuantityAvailable dcLINKWarehouseConfirmation |
| Work Order Issue Reversal | F0005 F0006 F3111 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4801 | FormatLocation GetQuantityAvailable dcLINKInventoryTransfers dcLINKWOInventoryIssues |
| Pack Confirmation | F0005 F0006 F0101 F41001 F41002 F4102 F4211 | FormatLocation dcLINKInterfacePackConfirmation dcLINKShipmentConfirmation |
| Customer Returns | F0005 F0006 F0101 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4211 | FormatLocation GetQuantityAvailable dcLINKLotStatusUpdate dcLINKShipmentConfirmation |
| LPN Cycle Count | F0005 F0006 F41002 F4101 F4102 F41021 F4108 F4140 F4141 F46L10 F46L11 F46L42 | FormatLocation GetDistributedNextNumber GetQuantityAvailable dcLINKCycleCountEntry dcLINKInterfaceDetailLPNCount |
| LPN Adjustment, Negative | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F46L10 F46L11 | CalculateQuantitynotinLPN FormatLocation GetDistributedNextNumber GetQuantityAvailable dcLINKInterfaceAddRemoveLPN dcLINKInventoryActivity |
| LPN Inventory Transfer | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4611 F46L10 F46L11 | FormatLocation GetDistributedNextNumber GetQuantityAvailable dcLINKInterfaceAddRemoveLPN dcLINKInterfaceLPNTransferIssues dcLINKInterfaceParentChildLPN dcLINKInventoryTransfers |
| License Plate Maintenance | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F46091 F46L10 F46L11 F46L99 | FormatLocation GetDistributedNextNumber GetQuantityAvailable dcLINKInterfaceAddRemoveLPN dcLINKInterfaceParentChildLPN dcLINKInventoryTransfers |
| LPN Adjustment, Positive | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F46L10 F46L11 | FormatLocation GetDistributedNextNumber GetQuantityAvailable dcLINKInterfaceAddRemoveLPN dcLINKInterfaceParentChildLPN dcLINKInventoryActivity |
| LPN Inventory Issues | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F46L10 F46L11 | CalculateQuantitynotinLPN FormatLocation GetDistributedNextNumber GetQuantityAvailable dcLINKInterfaceAddRemoveLPN dcLINKInventoryActivity |
| LPN Inventory Inquiry | F0006 F4100 F41001 F4101 F4102 F41021 F4108 F46L10 F46L11 | FormatLocation GetDistributedNextNumber GetQuantityAvailable |
| LPN Reclassification | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F46L10 F46L11 | CalculateQuantitynotinLPN FormatLocation GetDistributedNextNumber GetNextUniqueKeyID GetQuantityAvailable dcLINKInterfaceAddRemoveLPN dcLINKInventoryReclassification |
| LPN Pick Confirmation | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4211 F46L10 F46L11 | FormatLocation GetDistributedNextNumber GetQuantityAvailable dcLINKShipmentConfirmation |
| LPN Warehouse Confirmation | F0005 F0006 F0101 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4611 F46L10 F46L11 | FormatLocation GetDistributedNextNumber GetQuantityAvailable dcLINKWarehouseConfirmation |
| LPN Purchase Order Receipt | F0005 F0006 F0101 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4301 F43090 F43091 F4311 F43121 F46011 F46L10 F46L11 | FormatLocation GetDistributedNextNumber GetQuantityAvailable LotNumberAssignByProcessType dcLINKInterfaceAddRemoveLPN dcLINKInterfaceParentChildLPN dcLINKPurchaseOrderReceipts |
| LPN Receipt Routing | F0005 F0006 F0101 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4301 F43090 F43091 F43092 F4311 F43121 F46L10 F46L11 | FormatLocation GetDistributedNextNumber GetQuantityAvailable GetUDCDescriptionAllLanguages dcLINKInterfaceAddRemoveLPN dcLINKReceiptRouting |
| LPN Customer Returns | F0005 F0006 F0101 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4211 F46L10 F46L11 | FormatLocation GetDistributedNextNumber GetQuantityAvailable dcLINKInterfaceAddRemoveLPN dcLINKInterfaceParentChildLPN dcLINKInventoryTransfers dcLINKLotStatusUpdate dcLINKShipmentConfirmation |
| LPN Work Order Completion | F0005 F0006 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F46L10 F46L11 F4801 | FormatLocation GetDistributedNextNumber GetQuantityAvailable ND3N1114 dcLINKInterfaceAddRemoveLPN dcLINKInterfaceParentChildLPN |
| LPN Work Order Parts Inquiry | F0006 F3111 F4101 F4102 F41021 F4108 F46L10 F46L11 F4801 | FormatLocation GetQuantityAvailable |
| Label Reprint | F4108 | none |
| Work Order Issues | F0005 F0006 F3111 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F4801 | FormatLocation GetQuantityAvailable dcLINKWOInventoryIssues |
| LPN Work Order Issues | F0005 F0006 F3111 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F46L10 F46L11 F4801 | CalculateQuantitynotinLPN FormatLocation GetDistributedNextNumber GetQuantityAvailable dcLINKInterfaceAddRemoveLPN dcLINKWOInventoryIssues |
| LPN Work Order Issue Reversal | F0005 F0006 F3111 F4100 F41001 F41002 F4101 F4102 F41021 F4108 F46L10 F46L11 F4801 | FormatLocation GetDistributedNextNumber GetQuantityAvailable dcLINKInterfaceAddRemoveLPN dcLINKInventoryTransfers dcLINKWOInventoryIssues |
