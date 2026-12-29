# id, name, group, helpfile, titleId, description
P='_JDE_Base_F2_'
APPS=[]
def a(i,n,g,h,t,d,full=None): APPS.append(dict(id=full or P+i,name=n,group=g,help=h,title=t,desc=d))
a('Inv_Inquiry','Inventory Inquiry','Inventory','HELP_InvInquiry','02810','Look up stock by item, lot or location')
a('Inv_Adj_Positive','Inventory Adjustment, Positive','Inventory','HELP_InvAdjPositive','26353','Add stock to a location')
a('Inv_Adj_Negative','Inventory Adjustment, Negative','Inventory','HELP_InvAdjNegative','26340','Remove stock from a location')
a('Inv_Issues','Inventory Issues','Inventory','HELP_InvIssues','01215','Issue stock out of inventory')
a('Inv_Transfer','Inventory Transfer','Inventory','HELP_InvTransfer','01217','Move one item between locations or branches')
a('Inv_Cart_Transfer','Inventory Cart Transfer','Inventory','HELP_InvTransfer','10697','Load several items on a cart, then put them away')
a('Inv_Reclass','Inventory Reclassification','Inventory','HELP_InvReclass','01216','Change the lot, grade or item of stock')
a('Lot_Status_Update','Lot Status Update','Inventory','HELP_LotStatusUpdate','10600','Hold or release a lot')
a('Cycle_Count','Cycle Count','Counting','HELP_CycleCount','01218','Count from a JDE cycle count')
a('Cycle_Count_Blind','Cycle Count, Non Directed','Counting','HELP_CycleCount','10701','Count without being directed line by line')
a('PO_Receipt','Purchase Order Receipt','Purchasing','HELP_POReceipt','02661','Receive goods against a purchase order')
a('Receipt_Routing','Receipt Routing','Purchasing','HELP_ReceiptRouting','10602','Move received goods through inspection and staging steps')
a('PO_Approval','Purchase Order Approval','Purchasing','HELP_POApproval','26148','Approve or reject purchase orders')
a('Pick_Confirmation','Pick Confirmation','Sales orders','HELP_PickConfirm','01201','Confirm picks for sales orders')
a('Pack_Confirmation','Pack Confirmation','Sales orders','HELP_PackConfirm','10601','Pack picked goods into cartons and pallets')
a('Ship_Confirmation','Ship Confirmation','Sales orders','HELP_ShipConfirm','40145','Confirm shipments')
a('RMA_Returns','Customer Returns','Sales orders','HELP_RMAReturns','10605','Receive returned goods')
a('Warehouse_Confirm','Warehouse Confirmation','Warehouse management','HELP_WarehouseConfirm','10603','Confirm directed picks, putaways and replenishments')
a('WO_Issues','Work Order Issues','Manufacturing','HELP_WOIssue','01228','Issue components to a work order')
a('WO_Completion','Work Order Completion','Manufacturing','HELP_WOCompletion','01229','Report finished goods and scrap')
a('WO_Reversals','Work Order Issue Reversal','Manufacturing','HELP_WOReversal','10699','Return issued components to stock')
a('WO_Time_Entry','Work Order Time Entry','Manufacturing','HELP_WOTimeEntry','10698','Record labour time')
a('WO_Parts_Inquiry','Work Order Parts Inquiry','Manufacturing','HELP_WOPartsInquiry','10700','See the parts list and what is still needed')
a('KanbanCheckOut','Kanban Check Out','Manufacturing','HELP_KanbanCheckOut','01227','Consume a kanban container')
a('KanbanCheckIn','Kanban Check In','Manufacturing','HELP_KanbanCheckIn','01226','Return a full kanban container')
a('FA_Inquiry','Fixed Asset Inquiry','Fixed assets','HELP_FAInquiry','10705','Look up an asset')
a('FA_Count','Fixed Asset Count','Fixed assets','HELP_FACount','10702','Count assets by location')
a('FA_Create','Fixed Asset Create','Fixed assets','HELP_FACreate','10703','Create an asset record')
a('FA_Transfer','Fixed Asset Transfer','Fixed assets','HELP_FATransfer','10706','Move an asset')
a('FA_Change_Owner','Fixed Asset Change Owner','Fixed assets','HELP_FAChangeOwner','10707','Assign an asset to another person')
a('FA_Disposal','Fixed Asset Disposal','Fixed assets','HELP_FADisposal','10704','Retire an asset')
G='License plates'
a('','License Plate Maintenance',G,None,'10740','Create, change and link license plates','JDE_Base_F2_LPN_Maintenance')
for i,n,h,t,d in [('LPN_Inv_Inquiry','LPN Inventory Inquiry','HELP_InvInquiry','10727','Look up stock by plate'),('LPN_Inv_Adj_Pos','LPN Adjustment, Positive','HELP_InvAdjPositive','10726','Add stock by plate'),('LPN_Inv_Adj_Neg','LPN Adjustment, Negative','HELP_InvAdjNegative','10725','Remove stock by plate'),('LPN_Inv_Issues','LPN Inventory Issues','HELP_InvIssues','10728','Issue stock by plate'),('LPN_Inv_Transfer','LPN Inventory Transfer','HELP_InvTransfer','10730','Move a plate'),('LPN_Inv_Reclass','LPN Reclassification','HELP_InvReclass','10729','Reclassify stock on a plate'),('LPN_Cycle_Count','LPN Cycle Count','HELP_CycleCount','10724','Count by plate'),('LPN_PO_Receipt','LPN Purchase Order Receipt','HELP_POReceipt','10732','Receive onto a plate'),('LPN_Rec_Routing','LPN Receipt Routing','HELP_ReceiptRouting','10733','Route a plate'),('LPN_Pick_Confirm','LPN Pick Confirmation','HELP_PickConfirm','10731','Pick by plate'),('LPN_RMA_Returns','LPN Customer Returns','HELP_RMAReturns','10734','Receive returns onto a plate'),('LPN_Whse_Confirm','LPN Warehouse Confirmation','HELP_WarehouseConfirm','10735','Confirm directed moves by plate'),('LPN_WO_Issues','LPN Work Order Issues','HELP_WOIssue','10738','Issue components by plate'),('LPN_WO_Completion','LPN Work Order Completion','HELP_WOCompletion','10736','Complete onto a plate'),('LPN_WO_Iss_Rev','LPN Work Order Issue Reversal','HELP_WOReversal','10737','Return components by plate'),('LPN_WO_Parts_Inq','LPN Work Order Parts Inquiry','HELP_WOPartsInquiry','10739','See parts needed, by plate')]: a(i,n,G,h,t,d)
a('','Label Reprint','Labels',None,None,'Print a saved label again','CI_Base_Reprint_Labels')
S=lambda *x:[P+i for i in x]
ALL=[x['id'] for x in APPS]
LP=[x['id'] for x in APPS if x['group']==G]
inv=S('Inv_Inquiry','Inv_Adj_Positive','Inv_Adj_Negative','Inv_Issues','Inv_Transfer','Inv_Cart_Transfer','Inv_Reclass','Lot_Status_Update','LPN_Inv_Inquiry','LPN_Inv_Adj_Pos','LPN_Inv_Adj_Neg','LPN_Inv_Issues','LPN_Inv_Transfer','LPN_Inv_Reclass')
pick=S('Pick_Confirmation','LPN_Pick_Confirm')
SEC={'General':[x for x in ALL if x!='CI_Base_Reprint_Labels'],'Screen behaviour':ALL,'Devices and sign-in':ALL,'Quantities and decimals':[x for x in ALL if x!='CI_Base_Reprint_Labels'],
'Inventory':inv,'Cycle counting':S('Cycle_Count','Cycle_Count_Blind','LPN_Cycle_Count'),'Purchasing and receiving':S('PO_Receipt','LPN_PO_Receipt'),'Receipt routing':S('Receipt_Routing','LPN_Rec_Routing'),'PO approval':S('PO_Approval'),
'Picking':pick,'Packing':S('Pack_Confirmation'),'Shipping':S('Ship_Confirmation'),'Customer returns':S('RMA_Returns','LPN_RMA_Returns'),'Directed warehouse moves':S('Warehouse_Confirm','LPN_Whse_Confirm'),
'Manufacturing':S('WO_Issues','WO_Completion','WO_Reversals','WO_Time_Entry','WO_Parts_Inquiry','LPN_WO_Issues','LPN_WO_Completion','LPN_WO_Iss_Rev','LPN_WO_Parts_Inq'),'Kanban':S('KanbanCheckIn','KanbanCheckOut'),
'Fixed assets':[x['id'] for x in APPS if x['group']=='Fixed assets'],'License plates':LP,
'Labels and printing':S('Inv_Cart_Transfer','Inv_Transfer','PO_Receipt','WO_Completion','LPN_Inv_Adj_Pos','LPN_Inv_Inquiry','LPN_Inv_Transfer','LPN_PO_Receipt','LPN_Rec_Routing','LPN_WO_Completion','LPN_WO_Iss_Rev')+['JDE_Base_F2_LPN_Maintenance','CI_Base_Reprint_Labels']}
OV={'inq_display':S('Inv_Inquiry','LPN_Inv_Inquiry'),'inq_zero':S('Inv_Inquiry','LPN_Inv_Inquiry'),'av_adj':S('Inv_Adj_Negative','LPN_Inv_Adj_Neg'),'av_issue':S('Inv_Issues','LPN_Inv_Issues'),
'av_xfer':S('Inv_Transfer','Inv_Cart_Transfer','LPN_Inv_Transfer'),'xfer_from':S('Inv_Transfer','Inv_Cart_Transfer','LPN_Inv_Transfer'),'reclass_item':S('LPN_Inv_Reclass'),'lotmaster':S('Lot_Status_Update'),
'po_types':S('PO_Receipt','Receipt_Routing','LPN_PO_Receipt','LPN_Rec_Routing'),'so_types':S('Pick_Confirmation','LPN_Pick_Confirm','Pack_Confirmation','Ship_Confirmation','Warehouse_Confirm','LPN_Whse_Confirm'),
'wo_unplanned':S('WO_Issues','LPN_WO_Issues'),'av_wo':S('WO_Issues','LPN_WO_Issues'),'wo_scrap':S('WO_Completion','LPN_WO_Completion'),'wo_scrap_reason':S('WO_Completion','LPN_WO_Completion'),
'lpn_partial':S('LPN_Rec_Routing'),'lpn_rrby':S('LPN_PO_Receipt','LPN_Rec_Routing','LPN_RMA_Returns'),'lpn_ccparent':S('LPN_Cycle_Count'),'lpn_ccdetail':S('LPN_Cycle_Count'),'whs_lpn':S('LPN_Whse_Confirm'),'rma_loc':S('LPN_RMA_Returns'),'lpn_scanloc':S('LPN_Inv_Adj_Neg','LPN_Inv_Transfer'),
'reason':S('Inv_Adj_Negative','Inv_Adj_Positive','Inv_Issues','Inv_Reclass','RMA_Returns','WO_Completion','LPN_Inv_Adj_Neg','LPN_Inv_Adj_Pos','LPN_Inv_Issues','LPN_Inv_Reclass','LPN_RMA_Returns','LPN_WO_Completion'),
'cost':S('Inv_Adj_Positive','LPN_Inv_Adj_Pos'),'print_days':['CI_Base_Reprint_Labels']}
OV['reason_udc']=OV['reason']

_M=['JDE_Base_F2_LPN_Maintenance']
OV.update({'fmt_qty':S('Cycle_Count','RMA_Returns','LPN_Cycle_Count','LPN_RMA_Returns')+_M,'fmt_price':S('PO_Approval'),
'reason':S('Inv_Adj_Negative','Inv_Adj_Positive','Inv_Issues','Inv_Reclass','LPN_Inv_Adj_Neg','LPN_Inv_Adj_Pos','LPN_Inv_Issues','LPN_Inv_Reclass'),
'cost':S('Inv_Adj_Negative','Inv_Adj_Positive','Inv_Issues','LPN_Inv_Adj_Neg','LPN_Inv_Adj_Pos','LPN_Inv_Issues'),
'av_adj':S('Inv_Adj_Negative','LPN_Inv_Adj_Neg','LPN_Inv_Issues','LPN_Inv_Transfer'),'av_issue':S('Inv_Issues'),'av_xfer':S('Inv_Transfer','Inv_Cart_Transfer'),
'cc_recount':S('Cycle_Count','LPN_Cycle_Count'),'lpn_remove':_M,'lpn_addmsg':_M,'lpn_auto':S('LPN_PO_Receipt','LPN_RMA_Returns','LPN_WO_Completion'),
'lpn_menu':S('LPN_Cycle_Count','LPN_Inv_Transfer','LPN_Inv_Adj_Pos','LPN_PO_Receipt','LPN_WO_Iss_Rev','LPN_Rec_Routing','LPN_RMA_Returns','LPN_WO_Issues','LPN_WO_Completion'),
'lpn_parentonly':S('LPN_Cycle_Count','LPN_Inv_Transfer','LPN_Inv_Adj_Pos','LPN_PO_Receipt','LPN_WO_Iss_Rev','LPN_RMA_Returns','LPN_WO_Issues','LPN_WO_Completion'),
'lpn_parentconf':S('LPN_PO_Receipt','LPN_RMA_Returns','LPN_WO_Completion'),
'po_company':S('PO_Receipt','Receipt_Routing','PO_Approval','LPN_PO_Receipt','LPN_Rec_Routing'),'po_status':OV['po_types'],
'ab_number':S('KanbanCheckIn','KanbanCheckOut','WO_Time_Entry','PO_Approval')+[x['id'] for x in APPS if x['group']=='Fixed assets'],
'pick_by':S('Pick_Confirmation','LPN_Pick_Confirm','Warehouse_Confirm','LPN_Whse_Confirm'),'print_days':['CI_Base_Reprint_Labels']})
OV['explain']=OV['cost'];OV['reason_udc']=OV['reason']
