# Question bank. o=(label, effect, value) for single-element choices; value may be dict for multi-element.
Q=[]
def q(id,sec,text,why,el=None,o=None,f=None,who='Operations',show=None,note=None,apps=None):
    Q.append(dict(id=id,sec=sec,q=text,why=why,el=el,o=o,f=f,who=who,show=show,note=note,apps=apps))
YN=lambda y,n,yv,nv:[("Yes",y,yv),("No",n,nv)]
J='JDE team'; A='Platform admin'
# ---------------- General
s='General'
q('branch',s,"Which branch/plant should appear by default when a user opens an app?","Every app starts from a branch/plant. The default saves a scan on every transaction.",'JDE_BRANCH',f=dict(label='Default branch/plant (JDE MCU)',ph='30',eff="Users see this branch/plant already filled in. If prompting is off, every transaction posts here."),note="Usually differs by user or site. Add an exception for each group that works in a different branch.")
q('branch_prompt',s,"When should the app ask the user for a branch/plant?","This decides whether users can work across branches or are locked to their own.",'JDE_BP_PROCESSING_FLAG',o=[
("Never ask","The branch screens are skipped and the default branch is always used. Fastest for single-site users.","D"),
("Ask for the From branch only","The user confirms or changes the branch stock leaves from. The To branch follows the default.","F"),
("Ask for the To branch only","The user confirms or changes the branch stock goes to. The From branch follows the default.","T"),
("Ask for both","The user confirms From and To on every transaction. Best where people move stock between branches.","B"),
("Ask for To, but let the user change From","From is defaulted and hidden from the normal flow, but it can still be changed when needed.","C")])
q('branch_type',s,"Should users only see certain types of branch/plant?","JDE branches have a type code. A filter keeps offices, projects or non-stock branches out of the lookup.",'JDE_Branch_Type_1',o=[("No, show all branches","The branch lookup is not filtered.",""),("Yes, limit to one branch type","Only branches with the type you enter can be selected.",{'ask':'JDE_Branch_Type_1','label':'JDE branch type code','ph':'BP'})],note="The shipped value is the literal words 'Default Text', so this must be set one way or the other.")
q('txn_user',s,"Whose name should appear on transactions in JDE?","JDE stamps a user on every transaction. Audit teams usually care about this.",'JDE_Transaction_UserID',o=[("The JDE connection user","Leaves the setting blank. The apps do not pass a specific user, so JDE records the connection's own user.",""),("A named JDE user for each person","The JDE user ID held for each MEP user is passed to JDE with each transaction.",{'ask':'JDE_Transaction_UserID','label':'Default JDE user ID (add one exception per person)','ph':'JSMITH'})],who=J)
q('ab_number',s,"What JDE address book number should be used by default?","Used where a transaction needs a person, such as the approver in PO Approval.",'JDE_AB_NUMBER',f=dict(label='Address book number',ph='1001',eff="This number is used as the default person on transactions that need one."),who=J,note="Normally one number per user. The shipped value 1001 is only a sample.")
q('date_mask',s,"How should dates be shown and typed?","A wrong date order leads to wrong expiry dates.",'USER_DATE_MASK',o=[("MM/DD/YYYY (US)","Users see and enter 12/31/2026.","MM/DD/YYYY"),("DD/MM/YYYY","Users see and enter 31/12/2026.","DD/MM/YYYY"),("YYYY/MM/DD","Users see and enter 2026/12/31.","YYYY/MM/DD")],note="Set by site, so different countries can use different formats.")
q('xref',s,"Do people scan supplier, customer or UPC codes instead of your own item number?","The apps can look a scanned code up in the JDE item cross-reference table.",'JDE_XREF_LOOKUP',o=YN("Any code held in JDE item cross references is accepted and converted to your item number.","Only your own item numbers are accepted. Supplier and UPC codes are rejected as invalid.","Y","N"))
q('barcode2d',s,"Do your labels carry several values in one barcode, such as item, lot and quantity?","One scan can fill several fields if the barcode uses a separator.",'JDE_BARCODE_PARSE',o=YN("A single scan is split at the separator and fills the matching fields.","Each scan fills one field only.","Y","N"))
q('barcode_sep',s,"Which character separates the values in that barcode?","The app splits the scan at this character.",'JDE_BARCODE_SEP',f=dict(label='Separator character',ph='@',eff="The scan is split wherever this character appears. It must never occur inside an item, lot or location."),show={'barcode2d':['Yes']})
q('loc_format_in',s,"Do your location labels include separators, such as A-01-02?","JDE stores locations without separators, so the app has to know whether to strip them.",'JDE_Allow_Formatted_Locations',o=YN("Users can scan or type a location with its separators.","Locations must be scanned or typed exactly as JDE stores them.","On","Off"))
q('loc_format_out',s,"Should the app display locations with separators?","Easier to read, but it should match your physical labels.",'JDE_Display_Formatted_Location',o=YN("Locations show in the JDE display format, such as A-01-02.","Locations show as stored, such as A0102.","1","0"))
q('reason',s,"Should users give a reason code for stock changes?","Reason codes support shrink and adjustment reporting.",'JDE_REASONCODE_PROMPT',o=YN("The app asks for a reason code from your JDE list.","No reason code is asked for or sent.","On","Off"))
q('reason_udc',s,"Which JDE list holds your reason codes?","The app reads the valid codes from a JDE user-defined code table.",f=dict(label='Reason code list',multi=[('JDE_INV_IA_SY','System code','42'),('JDE_INV_IA_RT','Code type','42')],eff="Users pick from the codes in this list."),el=['JDE_INV_IA_SY','JDE_INV_IA_RT'],who=J,show={'reason':['Yes']})
q('explain',s,"Should users be able to type an explanation on a transaction?","The text is saved in JDE as the transaction explanation.",'JDE_TREX_PROMPT',o=YN("An explanation screen is added.","No explanation screen is shown.","Y","N"))
q('cost',s,"Should users enter a unit cost when they adjust stock?","Most companies let JDE use its own cost.",'JDE_COST_PROMPT',o=YN("A cost screen is added. Users on the floor can see and affect cost.","No cost screen. JDE uses its own cost.","Y","N"))
# ---------------- Screen behaviour
s='Screen behaviour'
q('review',s,"Should users see a summary to check before a transaction posts?","Adds a step, but catches mistakes.",'APP_ReviewTransaction',o=YN("A review screen shows all entered values before posting.","The transaction posts straight after the last entry.","Y","N"))
q('success',s,"Should the app confirm each successful transaction?","A confirmation reassures new users. Fast, repetitive work may not need it.",['APP_Show_Transaction_Success','JDE_SHOW_TRANSACTION_SUCCESS'],o=[("Yes","A success screen appears after every transaction.",{'APP_Show_Transaction_Success':'Y','JDE_SHOW_TRANSACTION_SUCCESS':'1'}),("No","The app goes straight to the next transaction. Errors are still shown.",{'APP_Show_Transaction_Success':'N','JDE_SHOW_TRANSACTION_SUCCESS':'0'})])
q('msgstyle',s,"How should messages appear?","Affects how disruptive a message is.",'APP_MessageTypeDefault',o=[("Full screen","The message takes over the screen and must be acknowledged.","U"),("Pop-up box","A small box appears over the current screen.","D")])
q('back',s,"When a user presses Back, should their earlier entry still be there?","",'APP_Retain_Values_On_Back',o=YN("The earlier value is shown and can be accepted or changed.","The field is empty and must be entered again.","Y","N"))
q('listreturn',s,"After picking from a lookup list, what should happen?","",'APP_List_Return_To_Prompt',o=[("Return to the field so the user can confirm","The picked value is placed in the field and the user continues from there.","1"),("Move straight on","The picked value is accepted and the next step opens. One less tap.","0")])
q('searchopt',s,"How should users open a lookup list?","",'APP_Prompt_Search_Options',o=[("Search icon and button","Both are shown.","A"),("Icon only","Leaves more room on small screens.","I"),("Button only","Larger touch target for gloved hands.","B")])
q('listfilter',s,"Should users be able to filter long lists?","",'APP_List_Data_Filtering',o=YN("A filter box is added to lists.","Lists can be scrolled but not filtered.","Y","N"))
q('listheader',s,"Should lists show an instruction such as 'Select Item'?","",'APP_Show_List_Select_Header',o=YN("The instruction is shown above the list.","No instruction, which leaves room for more rows.","Y","N"))
q('bigcount',s,"Should the app warn users before it loads a very long list?","Large lists are slow on a mobile connection.",'APP_Show_Record_Count_Warning',o=YN("The user is warned and can narrow the search first.","The list loads without a warning.","Y","N"))
q('bigcount_n',s,"How many records should trigger that warning?","",'APP_RecordCount_Warn_Threshold',f=dict(label='Records (20 to 500, in tens)',ph='100',type='number',min=20,max=500,step=10,eff="Searches that find more than this number show the warning first."),show={'bigcount':['Yes']})
s='Devices and sign-in'
q('camera',s,"Will anyone scan with a phone or tablet camera instead of a scanner?","",'FASTG2_AllowCameraBarcodeScan',o=YN("A camera scan option is shown on entry screens.","Only a built-in or attached scanner can be used.","1","0"))
q('theme',s,"Which screen colours suit your lighting?","",'FASTG2_Theme',o=[("Default theme","The standard colours.","D"),("Light theme","A light background, often easier to read in bright areas.","L")])
q('textsize',s,"How large should text be?","",'FASTG2_AppFontSize',o=[("Small","More information fits on the screen.","SMALL"),("Standard","The standard size for each device type.","DEFAULT"),("Large","Easier to read at arm's length, with less on each screen.","LARGE"),("Largest","For vehicle-mounted screens or users who need larger text.","LARGEST")])
q('screenlayout',s,"How large should buttons and fields be?","",'FASTG2_PresetScreenSizes',o=[("Suggested","The recommended size for the device.","R"),("Small","More fits on the screen.","S"),("Large","Larger touch targets.","L1"),("Larger","The largest touch targets, for gloved hands.","L2")])
q('usersettings',s,"May users change display settings themselves?","",['FASTG2_AllowUserAppSettings','FASTG2_AdminOnlyAppSettings'],o=[("Yes, everyone","Each user can change text size, theme and layout.",{'FASTG2_AllowUserAppSettings':'1','FASTG2_AdminOnlyAppSettings':'0'}),("Administrators only","Settings are available to administrators only.",{'FASTG2_AllowUserAppSettings':'1','FASTG2_AdminOnlyAppSettings':'1'}),("No one","The settings option is hidden, so every device looks the same.",{'FASTG2_AllowUserAppSettings':'0','FASTG2_AdminOnlyAppSettings':'1'})])
q('logoff',s,"Can users sign out from inside an app?","Useful on shared devices.",'FASTG2_AllowUserLogoffInApp',o=YN("A sign-out option is shown in the app.","Users must return to the main menu to sign out.","1","0"))
q('exitconfirm',s,"Should the app ask 'are you sure?' when a user exits?","",'FASTG2_ConfirmOnExit',o=YN("Protects against leaving a transaction by accident.","The app closes straight away.","1","0"))
q('onlinecheck',s,"Should the app keep checking its connection?","The JDE apps only work while connected.",'FASTG2_AutoOnlineCheck',o=YN("The connection is checked regularly and shown on screen. Useful where wireless coverage is patchy.","The connection is checked only when a transaction needs it.","1","0"))
q('onlinefreq',s,"How often should it check, in seconds?","",'FASTG2_OnlineCheckFrequency',f=dict(label='Seconds between checks',ph='120',type='number',min=10,max=3600,step=1,eff="More frequent checks notice a lost connection sooner but use more battery and network traffic."),show={'onlinecheck':['Yes']})
q('sound',s,"Should the app play a sound with messages?","",'FASTG2_NotificationSound',o=YN("Messages make a sound.","Messages are silent.","1","0"))
q('logo',s,"Should your company logo appear in the apps?","",'FASTG2_UseCustomerLogo',o=YN("Your logo replaces the standard one. Send the image file with this answer file.","The standard logo is shown.","1","0"))
# ---------------- Quantities
s='Quantities and decimals'
DEC=[("Whole numbers","1,250","#########0"),("1 decimal","1,250.5","#########0.0"),("2 decimals","1,250.50","#########0.00"),("3 decimals","1,250.500","#########0.000"),("4 decimals","1,250.5000","#########0.0000")]
dd=lambda w:[(a,f"{w} show as {b.replace(',','')}.",c) for a,b,c in DEC]
q('fmt_qty',s,"How many decimals should quantities show?","If you stock by weight or length, whole numbers would hide part of the quantity.",'APP_Quantity_Formatting',o=dd('Quantities'))
q('fmt_cost',s,"How many decimals should costs show?","",'APP_Cost_Formatting',o=dd('Costs'))
q('fmt_price',s,"How many decimals should prices show?","",'APP_Price_Formatting',o=dd('Prices'))
q('entrylimits',s,"What is the largest quantity a user should be able to type?","A limit stops an item barcode being scanned into the quantity field.",['MISC_WHOLE','MISC_DECIMALS'],f=dict(label='Digits allowed',multi=[('MISC_WHOLE','Digits before the decimal point (0 to 6)','6'),('MISC_DECIMALS','Digits after the decimal point (0 to 6)','4')],type='number',min=0,max=6,step=1,eff="Entries with more digits than this are rejected."))
q('divisors',s,"How does JDE store decimals for these values?","JDE stores numbers without a decimal point. The app divides by this number. Your JDE team can read it from the data dictionary.",['JDE_QTY_DECIMALS','JDE_COST_DECIMALS','JDE_PRICE_DECIMALS','JDE_LINE_DECIMALS'],f=dict(label='Divisors',multi=[('JDE_QTY_DECIMALS','Quantity divisor (1 = no decimals, 100 = 2 decimals)','1'),('JDE_COST_DECIMALS','Cost divisor (10000 = 4 decimals)','1'),('JDE_PRICE_DECIMALS','Price divisor (10000 = 4 decimals)','1'),('JDE_LINE_DECIMALS','Order line divisor (1000 is standard)','1000')],type='number',min=1,eff="A wrong divisor makes quantities or costs wrong by a factor of ten or more."),who=J,note="Check these against real JDE records before go-live. The shipped cost and price divisors are 1.")
# ---------------- LPN
s='License plates'
q('lpn_on',s,"Do you track stock by license plate, for example one label for a whole pallet?","This switches license plate handling on in the 17 license plate apps.",'LPN_ProcessingFlag',o=YN("Users can scan one plate to move, count, pick or issue everything on it.","License plate handling stays off and the other license plate questions are skipped.","1","0"))
L={'lpn_on':['Yes']}
q('lpn_store',s,"Where are license plates held?","",'LPN_JDEProcess',o=[("In JDE license plate tables","Uses standard JDE license plate processing (F46L tables). JDE must be set up for it.","1"),("In the mobile platform's own tables","Uses the LP_ tables delivered with the apps. JDE does not see the plates.","0")],show=L,who=J)
q('lpn_loose',s,"Can the same location hold both plated and loose stock?","",'LPN_AllowLooseStock',o=YN("Both plated and loose stock are allowed.","All stock must be on a license plate.","Y","N"),show=L)
q('lpn_full',s,"Should one scan process everything on a plate?","",'LPN_AllowFullLPNProcessing',o=YN("The whole plate is processed in one step.","Each item or lot on the plate is processed separately.","1","0"),show=L)
q('lpn_partial',s,"In receipt routing, can part of a plate be moved?","",'LPN_AllowPartialProcessing',o=YN("The user can enter less than the plate quantity.","The whole plate must move.","On","Off"),show=L,apps=['LPN_Rec_Routing'])
q('lpn_rrby',s,"Should receipt routing be done by license plate?","",'LPN_ProcessRoutingByLP',o=YN("Users scan a plate to move it through routing.","Users work by order and item.","On","Off"),show=L)
q('lpn_auto',s,"Who creates new license plate numbers?","",'LPN_AutoGenLPN',o=[("The system","The next number is generated and the prompt is skipped.","1"),("The user, from preprinted labels","The user scans or types the number.","0")],show=L)
q('lpn_format',s,"What should generated plate numbers look like?","",['LPN_ChildLPNFormat','LPN_ChildLPNPrefix','LPN_LPPrefix'],o=[("Prefix + date + next number","For example CILPN followed by the date and a running number.",{'LPN_ChildLPNFormat':'PREFIXDATENUM','ask2':[('LPN_ChildLPNPrefix','Plate prefix','CILPN')],'mirror':{'LPN_LPPrefix':'LPN_ChildLPNPrefix'}}),("Prefix + next number","For example CILPN followed by a running number.",{'LPN_ChildLPNFormat':'PREFIXNUM','ask2':[('LPN_ChildLPNPrefix','Plate prefix','CILPN')],'mirror':{'LPN_LPPrefix':'LPN_ChildLPNPrefix'}})],show={'lpn_on':['Yes'],'lpn_auto':['The system']})
q('lpn_scanloc',s,"After scanning a plate, must the user also scan its location?","",'LPN_LocationScanRequired',o=YN("The location must be scanned as well. Slower, but catches misplaced plates.","The location is read from the plate record.","Y","N"),show=L)
q('lpn_from',s,"Should license plate apps ask for the From location?","",'LPN_PromptFromLocation',o=YN("The From location is asked for.","The From location is taken from the plate.","1","0"),show=L)
q('lpn_toloc',s,"Should license plate apps ask for the To location?","",'LPN_PromptToLocation',o=YN("The To location is asked for.","The To location is not asked for.","1","0"),show=L)
q('lpn_tolpn',s,"Do people move stock from one plate to another?","",'LPN_PromptToLPN',o=YN("The app asks for a To plate.","No To plate is asked for.","1","0"),show=L)
q('lpn_menu',s,"Should the license plate menu be shown inside the apps?","",'LPN_ShowLPNMenu',o=YN("Menu buttons for license plate actions appear.","The buttons are hidden and users follow the standard flow.","1","0"),show=L)
q('lpn_addmsg',s,"Should the app offer to add loose stock to a plate?","",'LPN_ShowAddToLPNMessage',o=YN("A message offers to add loose stock to a plate.","No message is shown.","0","1"),show=L,note="In the shipped package the stored values are reversed (on = 0, off = 1). The answer file already allows for this.")
q('lpn_remove',s,"Can users take items off a plate?","",'LPN_AllowRemoveItemDetail',o=YN("A Remove from plate button is shown.","The button is hidden.","0","1"),show=L,note="In the shipped package the stored values are reversed (on = 0, off = 1). The answer file already allows for this.")
q('lpn_parent',s,"Do you stack plates inside plates, for example cartons on a pallet that each have a label?","",['LPN_AllowParentChildLPN'],o=YN("Parent and child plates can be linked.","Every plate stands alone.","1","0"),show=L)
P={'lpn_on':['Yes'],'lpn_parent':['Yes']}
q('lpn_parentonly',s,"Should the apps work only with the parent plate?","",'LPN_ParentLPNFlag',o=YN("Users process parent plates only.","Users can process parent or child plates.","1","0"),show=P)
q('lpn_parentconf',s,"Should users see a screen when a parent plate is created?","",'LPN_ConfirmCreateParent',o=YN("A Create parent plate screen is shown.","The parent plate is created without a screen.","1","0"),show=P)
q('lpn_parentprefix',s,"What prefix should parent plates have?","",'LPN_ParentLPNPrefix',f=dict(label='Parent prefix',ph='PLT',eff="Parent plate numbers start with this."),show=P,note="The parent number format has only a placeholder option in this release, so a custom parent format would need development.")
q('lpn_ccparent',s,"When counting, do you count by parent plate or by each child plate?","",'LPN_CycleCountByParentLPN',o=[("Parent plate","One scan covers everything under the parent.","1"),("Each child plate","Every child plate is counted.","0")],show=P,apps=['LPN_Cycle_Count'])
q('lpn_ccdetail',s,"When counting a plate, must the user confirm its contents?","",'LPN_ForceLPNDetailsCC',o=YN("The user enters the item, lot and quantity on the plate.","Scanning the plate is enough.","1","0"),show=L,apps=['LPN_Cycle_Count'])
q('lpn_errs',s,"Should users see an error if license plate history could not be saved?","",'LPN_ShowHistoryErrors',o=YN("The user sees the error.","The error is not shown to the user, so gaps in history can go unnoticed.","1","0"),show=L,who=A)
# ---------------- Inventory
s='Inventory'
AV=lambda w:[("On-hand quantity",f"{w} is allowed up to everything physically in the location, including committed stock.","H"),("Available quantity",f"{w} is limited to stock not already committed to orders.","A")]
q('inq_display',s,"What quantity should Inventory Inquiry show?","",'JDE_INQDISPLAY',o=[("On hand","Shows what is physically there.","H"),("Available","Shows what is not yet committed.","A"),("Both","Shows both figures side by side.","B")])
q('inq_zero',s,"Should inquiries list locations with zero stock?","",'APP_Allow_Zero_Qty_Inquiry',o=YN("Empty item locations are listed too. Helpful for finding a home location, but lists are longer.","Only locations holding stock are listed.","Y","N"))
q('av_adj',s,"When reducing stock with an adjustment, what is the limit?","",'JDE_IA_AV_CHK_TYPE',o=AV('An adjustment'))
q('av_issue',s,"When issuing stock, what is the limit?","",'JDE_II_AV_CHK_TYPE',o=AV('An issue'))
q('av_xfer',s,"When transferring stock, what is the limit?","",'JDE_IT_AV_CHK_TYPE',o=AV('A transfer'))
q('xfer_from',s,"Should Inventory Transfer ask which branch the stock is leaving?","",'JDE_IT_FROM_BP',o=YN("The From branch is asked for on each transfer.","The From branch follows the default.","Y","N"),note="This works alongside the general branch question. If you never ask for a branch, leave this at No.")
q('reclass_item',s,"Can a reclassification change the item number, or only the lot or grade?","",'JDE_RECLASS_CHG_ITEM',o=YN("The app asks for a To item.","The item stays the same and no To item is asked for.","1","0"))
q('lotmaster',s,"May warehouse users update lot details, such as expiry date?","",'ALLOW_LOT_MASTER_UPDATE',o=YN("A menu option to update the lot master appears in Lot Status Update.","Users can change lot status only.","1","0"))
q('inv_versions',s,"Which JDE versions should inventory transactions use?","Versions carry the JDE processing options. They decide document types, G/L behaviour and defaults.",f=dict(label='JDE versions',multi=[('JDE_INVADJ_NEGATIVE_VERSION','Adjustment, negative','ZJDE0001'),('JDE_ND3N4114DW','Adjustment, positive','ZJDE0001'),('JDE_INV_ISSUE_VERSION','Issue','ZJDE0001'),('JDE_VERS_P4113_IT','Transfer','DSI0001'),('JDE_INV_RECLASS_VERSION','Reclassification','DSI0001'),('JDE_P4108_VERSION','Lot status update','DSI0001')],eff="Each transaction runs with the processing options in the named version. The version must already exist in JDE."),el=['JDE_INVADJ_NEGATIVE_VERSION','JDE_ND3N4114DW','JDE_INV_ISSUE_VERSION','JDE_VERS_P4113_IT','JDE_INV_RECLASS_VERSION','JDE_P4108_VERSION'],who=J)
# ---------------- Counting
s='Cycle counting'
q('cc_recount',s,"If a count does not match JDE, should the user be asked to count again?","",'JDE_CC_RECOUNT',o=YN("A mismatch triggers a recount prompt before the count is saved. In effect this tells the counter that the figure is wrong.","The first count is accepted. Differences are handled in JDE.","Y","N"))
q('cc_status',s,"Which cycle count statuses are ready to be counted on the device?","Only counts inside this status range are listed.",['JDE_CC_STATUSFROM','JDE_CC_STATUSTO'],f=dict(label='Status range',multi=[('JDE_CC_STATUSFROM','From status','20'),('JDE_CC_STATUSTO','To status','30')],eff="Counts outside this range do not appear on the device."),who=J)
q('cc_extra',s,"Is there another count detail status that should be included?","An extra JDE count code (PJCCCD) used when reading count detail.",'JDE_CC_PJCCCD',f=dict(label='Additional code',ph='1',eff="Count lines with this code are also retrieved."),who=J)
q('cc_version',s,"Which JDE version should cycle count entry use?","",'JDE_ND3N4141',f=dict(label='Version',ph='ZJDE0001',eff="Counts post with this version's processing options."),who=J)
# ---------------- Receiving
s='Purchasing and receiving'
q('po_over',s,"Can receivers take in more than was ordered?","",'JDE_PO_ALLOW_OVER_RECV',o=YN("Receivers can enter more than the open quantity. JDE tolerance rules may still stop it.","The app rejects a quantity above the open amount.","On","Off"))
q('po_under',s,"If less than the ordered quantity arrives, what should happen to the rest of the line?","",'JDE_PO_UNDER_RECV_OPTION',o=[("Keep it open","The balance stays open for a later delivery.","1"),("Close it","The line is closed and the balance is cancelled.","7"),("Ask the receiver","The receiver chooses on each short receipt.","P")])
q('po_loc_prompt',s,"Should receivers choose where received goods are placed?","",'JDE_PO_PROMPT_RECV_LOCN',o=YN("A location screen appears with the default filled in.","Everything is received into the default location.","Y","N"))
q('po_loc',s,"What is the default receiving location?","",'JDE_PO_RECV_LOCN',f=dict(label='Receiving location',ph='RECV',eff="Receipts go here unless the user changes it. The location must exist in every branch that uses it."),note="Often differs by site or dock. Add exceptions as needed.")
q('po_types',s,"Which purchase order types can be received on the device?","",['JDE_PO_DCTO_01','JDE_PO_DCTO_02','JDE_PO_DCTO_03'],f=dict(label='Order types (up to 3)',multi=[('JDE_PO_DCTO_01','Type 1','OP'),('JDE_PO_DCTO_02','Type 2','OM'),('JDE_PO_DCTO_03','Type 3','OT')],eff="Orders of any other type are not found.",blank=True),who=J)
q('po_status',s,"Which next statuses mean a purchase order line is ready to receive?","",['JDE_PO_NXTR_1','JDE_PO_NXTR_2','JDE_PO_NXTR_3'],f=dict(label='Next status (up to 3)',multi=[('JDE_PO_NXTR_1','Status 1','280'),('JDE_PO_NXTR_2','Status 2','400'),('JDE_PO_NXTR_3','Status 3','400')],eff="Lines at any other next status are not shown to receivers.",blank=True),who=J,note="Statuses 2 and 3 both ship as 400.")
q('po_company',s,"Which JDE company do purchase orders belong to?","",'JDE_PO_COMPANY',f=dict(label='Order company',ph='00001',eff="Orders are looked up in this company."),who=J,note="Add an exception for each user group that receives for another company.")
q('po_version',s,"Which JDE versions should PO receipt use?","",['JDE_PO_01_VERSION','JDE_PO_02_VERSION'],f=dict(label='Versions',multi=[('JDE_PO_01_VERSION','PO receipt','ZJDE0001'),('JDE_PO_02_VERSION','PO receipt with license plates','ZJDE0001')],eff="Receipts post with this version's processing options."),who=J)
s='Receipt routing'
q('rr_loc',s,"When moving goods through receipt routing, can the user change the location?","",'JDE_PO_REC_ROUTE_CHANGE_LOCN',o=YN("The user can send goods to a different location from the one in the route.","The route's location is always used.","On","Off"))
q('rr_setup',s,"How is receipt routing set up in JDE?","",['JDE_PO_RT_CODE','JDE_PO_REC_ROUTE_MOV_VERSION'],f=dict(label='Receipt routing',multi=[('JDE_PO_RT_CODE','Product code for route steps','43'),('JDE_PO_REC_ROUTE_MOV_VERSION','Movement version','DSI0001')],eff="Decides which route steps are shown and how the move posts."),who=J)
s='PO approval'
q('poa',s,"How are purchase orders approved in JDE?","",['JDE_POA_PO_TYPE','JDE_POA_APPROVAL_STATUS','ND3N4381PO','ND3N4381RQ'],f=dict(label='Approval setup',multi=[('JDE_POA_PO_TYPE','Order type to approve','OP'),('JDE_POA_APPROVAL_STATUS','Status that means waiting for approval','2N'),('ND3N4381PO','Approval version, purchase orders','ZJDE0002'),('ND3N4381RQ','Approval version, requisitions','ZJDE0001')],eff="Only orders of this type and status appear in the approver's list."),who=J)
q('poa_fmt',s,"How should amounts show in PO Approval?","",['JDE_POA_NUM_FRMT','JDE_POA_NUM_FRMT_WIN'],o=[("2 decimals","1250.00 on mobile devices and 1,250.00 on Windows.",{'JDE_POA_NUM_FRMT':'#0.00','JDE_POA_NUM_FRMT_WIN':'#,##0.00'}),("Whole numbers","1250 on mobile devices and 1,250 on Windows.",{'JDE_POA_NUM_FRMT':'#0','JDE_POA_NUM_FRMT_WIN':'#,##0'})])
q('poa_ws',s,"Should approvers be able to open attachments held in JDE?","Attachments are read through JDE web services (AIS), which need an address and a service account.",['JDE_DOMAIN','JDE_WS_VERSION'],o=[("Yes","Attachments can be opened from the approval screen once the web service is connected.",{'ask2':[('JDE_DOMAIN','Web service domain (no password)','ais.example.com'),('JDE_WS_VERSION','Web service version','v2')]}),("No","Approvers see order details only. The web service settings stay blank.",{'JDE_DOMAIN':'','JDE_WS_VERSION':''})],who=J,note="The service account user ID and password are not collected here. An administrator types them into the platform directly.")
# ---------------- Outbound
s='Picking'
PB=[("Let the user choose","A menu asks how to look the work up each time.",""),("Sales order number","The menu is skipped and the user scans an order number.","ORDER"),("Pick slip","The menu is skipped and the user scans a pick slip.","SLIP"),("Shipment number","The menu is skipped and the user scans a shipment.","SHIP"),("Load number","The menu is skipped and the user scans a load.","LOAD")]
q('so_types',s,"Which sales order types are picked, packed and shipped on the device?","",['JDE_ORDERTYPE_01','JDE_ORDERTYPE_02','JDE_ORDERTYPE_03','JDE_ORDERTYPE_04','JDE_ORDERTYPE_05'],f=dict(label='Order types (up to 5)',multi=[('JDE_ORDERTYPE_01','Type 1','SO'),('JDE_ORDERTYPE_02','Type 2','S4'),('JDE_ORDERTYPE_03','Type 3','ST'),('JDE_ORDERTYPE_04','Type 4',''),('JDE_ORDERTYPE_05','Type 5','')],eff="Orders of any other type are not found.",blank=True),who=J)
q('pick_by',s,"How do pickers identify the work to pick?","",'JDE_PICKCONFIRM_PROCESSBY',o=PB)
q('pick_list',s,"Should pickers choose lines from a list, or be led through them?","",'JDE_PICK_SELECT_LIST',o=[("Choose from a list","All open lines are listed and the picker decides the sequence.","Y"),("Led line by line","The app presents the next line automatically in its sort order.","N")])
q('pick_over',s,"Can a picker pick more than was ordered?","",'JDE_ALLOW_OVER_PICK',o=YN("Quantities above the ordered amount are accepted.","The app rejects a quantity above the open amount.","1","0"))
q('pick_split',s,"Can one order line be picked from more than one lot or location?","",'ALLOW_PARTIAL_LINE_SPLIT',o=YN("A short pick splits the line so that the rest can be picked elsewhere or later.","The line must be kept whole.","1","0"))
q('pick_loc_conf',s,"If a picker uses a different location from the one suggested, should they confirm it?","",'CONFIRM_OVERRIDE_LOCATION',o=YN("The app asks the picker to confirm the different location.","The different location is accepted without a question.","1","0"))
q('pick_lot_conf',s,"If a picker uses a different lot from the one suggested, should they confirm it?","",'CONFIRM_OVERRIDE_LOT',o=YN("The app asks the picker to confirm the different lot.","The different lot is accepted without a question.","1","0"))
q('pick_sellby',s,"Should the app check the sell-by date when a lot is picked?","",'VAL_SELL_BY_DATE',o=YN("The sell-by date of the lot is checked.","The sell-by date is not checked.","1","0"))
q('pick_bestby',s,"Should the app check the best-before date when a lot is picked?","",'VAL_BEST_BEFORE_DATE',o=YN("The best-before date of the lot is checked.","The best-before date is not checked.","1","0"))
q('pick_jde',s,"Which JDE statuses and version control picking?","",['JDE_PICK_ORDERSTATUS','JDE_PICK_LOADSTATUSFROM','JDE_PICK_LOADSTATUSTO','JDE_PICK_VERSION'],f=dict(label='Picking control',multi=[('JDE_PICK_ORDERSTATUS','Order line next status for picking','545'),('JDE_PICK_LOADSTATUSFROM','Load status from','30'),('JDE_PICK_LOADSTATUSTO','Load status to','50'),('JDE_PICK_VERSION','Pick confirm version','DSI0003')],eff="Lines or loads outside these statuses are not offered for picking."),who=J)
s='Packing'
q('pack_by',s,"How do packers identify the work to pack?","",'JDE_PACKCONFIRM_PROCESSBY',o=PB)
SS=lambda t:[("No label number",f"No {t} number is recorded.","0"),("Generate it automatically",f"The next {t} number is created by the system.","1"),("Scan or type it",f"The packer scans or types the {t} number from a preprinted label.","2")]
q('pack_carton',s,"How should carton (pack) SSCC numbers be assigned?","SSCC is the standard serial number on shipping labels. Many retailers need it for advance ship notices.",'JDE_PACK_PACK_SSCC_Option',o=SS('carton'))
q('pack_pallet',s,"How should pallet (tare) SSCC numbers be assigned?","",'JDE_PACK_TARE_SSCC_Option',o=SS('pallet'))
q('pack_status',s,"Should packing move the sales order line on to its next status in JDE?","",'JDE_PACK_ND3N4205_CALL',o=YN("Packing updates the order line through P4205.","The order line status does not change at packing.","1","0"),who=J)
q('pack_detail',s,"Should packing create carton and pallet detail in JDE?","",'JDE_PACK_ND3N4216_CALL',o=YN("Shipment pack detail is created through P4216. Needed for advance ship notices.","No pack detail is created.","1","0"),who=J)
q('pack_jde',s,"Which JDE statuses and versions control packing?","",['JDE_PACK_STATUSFROM','JDE_PACK_STATUSTO','JDE_PACK_ORDERSTATUS','JDE_PACK_VERSION','JDE_PACK_VER_ND3N4216'],f=dict(label='Packing control',multi=[('JDE_PACK_STATUSFROM','Line status from','555'),('JDE_PACK_STATUSTO','Line status to','555'),('JDE_PACK_ORDERSTATUS','Order line next status','550'),('JDE_PACK_VERSION','Pack confirm version (P4205)','DSI0005'),('JDE_PACK_VER_ND3N4216','Pack detail version (P4216)','DSI0002')],eff="Lines outside these statuses are not offered for packing."),who=J)
s='Shipping'
q('ship_by',s,"How do shippers identify the work to ship?","",'JDE_SHIPCONFIRM_PROCESSBY',o=PB)
q('ship_jde',s,"Which JDE status and version control ship confirmation?","",['JDE_SHIP_ORDERSTATUS','JDE_SHIP_CONFIRM_VERSION'],f=dict(label='Shipping control',multi=[('JDE_SHIP_ORDERSTATUS','Order line next status','560'),('JDE_SHIP_CONFIRM_VERSION','Ship confirm version','DSI0007')],eff="Only lines at this status can be shipped."),who=J)
s='Customer returns'
q('rma_types',s,"Which return order types are received on the device?","",['JDE_RMAORDERTYPE_01','JDE_RMAORDERTYPE_02','JDE_RMAORDERTYPE_03','JDE_RMATYPE_01'],f=dict(label='Return order types',multi=[('JDE_RMAORDERTYPE_01','Type 1','CO'),('JDE_RMAORDERTYPE_02','Type 2','C1'),('JDE_RMAORDERTYPE_03','Type 3','C2'),('JDE_RMATYPE_01','Default return type','CO')],eff="Returns of any other type are not found.",blank=True),who=J)
q('rma_jde',s,"Which JDE statuses and version control returns?","",['JDE_RMA_NXTR','JDE_RMA_ORDERSTATUS','JDE_VERS_P4205_RMA'],f=dict(label='Returns control',multi=[('JDE_RMA_NXTR','Valid next status','580'),('JDE_RMA_ORDERSTATUS','Order line next status','560'),('JDE_VERS_P4205_RMA','Returns receipt version','DSI0010')],eff="Only lines at these statuses can be received back."),who=J)
q('rma_loc',s,"Where should returned goods on license plates be placed?","",'LPN_RMA_LOCN',f=dict(label='Returns location',ph='RETURN',eff="Returned goods are placed here by default."),apps=['LPN_RMA_Returns'],show={'lpn_on':['Yes']})
# ---------------- Warehouse mgmt
s='Directed warehouse moves'
q('whs_listall',s,"Should users see every open warehouse suggestion, or look one up?","This applies if you run JDE Advanced Warehouse Management.",'JDE_WHS_PICK_LIST_ALL',o=[("Show all open suggestions","Users work from a full list.","On"),("Look up a specific one","Users must identify the work first.","Off")])
q('whs_lpn',s,"For license plate moves, should users see all open picks or choose by order, shipment or load?","",'JDE_WHS_SELECTBY_LPN',o=[("All open picks","Every open pick suggestion is listed.","1"),("Choose by order, shipment or load","A menu asks which one to work on.","0")],show={'lpn_on':['Yes']})
q('whs_jde',s,"Which JDE status and versions control warehouse confirmation?","",['_JDE_WHS_STATUS','JDE_P4617_Pick_Version','JDE_P4617_Putaway_Version','JDE_P4617_Replen_Version'],f=dict(label='Warehouse control',multi=[('_JDE_WHS_STATUS','Suggestion status','340'),('JDE_P4617_Pick_Version','Pick version','ZJDE0002'),('JDE_P4617_Putaway_Version','Putaway version','ZJDE0001'),('JDE_P4617_Replen_Version','Replenishment version','ZJDE0003')],eff="Only suggestions at this status can be confirmed."),who=J)
# ---------------- Manufacturing
s='Manufacturing'
q('wo_unplanned',s,"Can users issue a component that is not on the work order parts list?","",'JDE_WO_UnplannedIssueFlag',o=YN("Unplanned components can be issued and are added to the work order.","Only components on the parts list can be issued.","Y","N"))
q('av_wo',s,"When issuing to a work order, what is the limit?","",'JDE_WI_AV_CHK_TYPE',o=AV('A work order issue'))
q('wo_scrap',s,"Should operators record scrap when completing a work order?","",'JDE_WO_Completion_Allow_Scrap',o=YN("A scrap quantity screen is added.","Only good quantity is recorded.","On","Off"))
q('wo_scrap_reason',s,"Should they give a reason for the scrap?","",'JDE_WO_Completion_Scrap_Reason',o=YN("A scrap reason is asked for.","Scrap is recorded without a reason.","On","Off"),show={'wo_scrap':['Yes']})
q('wo_status',s,"Which work order statuses allow each activity?","",['JDE_MFG_WC_STATUSMIN','JDE_MFG_WC_STATUSMAX','JDE_MFG_WI_STATUSMIN','JDE_MFG_WT_STATUSMIN','JDE_MFG_WT_STATUSMAX'],f=dict(label='Work order statuses',multi=[('JDE_MFG_WC_STATUSMIN','Completion, lowest','40'),('JDE_MFG_WC_STATUSMAX','Completion, highest','95'),('JDE_MFG_WI_STATUSMIN','Issue, lowest','40'),('JDE_MFG_WT_STATUSMIN','Time entry, lowest','40'),('JDE_MFG_WT_STATUSMAX','Time entry, highest','45')],eff="Work orders outside the range are rejected."),who=J)
q('wo_versions',s,"Which JDE versions should work order transactions use?","",f=dict(label='Versions',multi=[('JDE_MFG_WI_VERSION','Issue','ZJDE0001'),('JDE_MFG_WI_REVERSE_VERSION','Issue reversal','ZJDE0001'),('JDE_MFG_WC_VERSION','Completion','ZJDE0001'),('JDE_MFG_WT_VERSION','Time entry','ZJDE0001'),('JDE_MFG_WO_VERSION','Work order create','ZJDE0001')],eff="Each transaction runs with the named version's processing options."),el=['JDE_MFG_WI_VERSION','JDE_MFG_WI_REVERSE_VERSION','JDE_MFG_WC_VERSION','JDE_MFG_WT_VERSION','JDE_MFG_WO_VERSION'],who=J)
s='Kanban'
q('kanban_v',s,"Which JDE versions should kanban use?","",['JDE_Kanban_Consumption_Version','JDE_Kanban_Supply_Version'],f=dict(label='Versions',multi=[('JDE_Kanban_Consumption_Version','Check out (consumption)','ZJDE0001'),('JDE_Kanban_Supply_Version','Check in (supply)','ZJDE0002')],eff="Decides how JDE replenishes a kanban when it is checked out or in."),who=J)
s='Fixed assets'
q('fa_prompt',s,"How do people identify an asset?","",'FA_PROMPT_TYPE',o=[("Unit or tag number","The app asks for the unit number, usually the asset tag.","U"),("JDE asset number","The app asks for the JDE asset number.","A")])
q('fa_version',s,"Which JDE version should asset updates use?","",'JDE_ND3N1201_VERS',f=dict(label='Version',ph='ZJDE0001',eff="Asset updates run with this version's processing options."),who=J)
# ---------------- Printing
s='Labels and printing'
q('print_on',s,"Should the apps print labels?","Printing needs the Enterprise Printing Platform or another label printing setup.",'APP_Print_Label_Flag',o=None)
q('print_labels',s,"Which label templates should be used?","",['ITEM_LABEL','LPN_LABEL','PO_RECEIPT_LABEL'],f=dict(label='Label template names',multi=[('ITEM_LABEL','Item label','ITEM'),('LPN_LABEL','License plate label','CIBASE_LPN_LABEL_6X4'),('PO_RECEIPT_LABEL','PO receipt label','')],eff="These names must match the templates on the print server exactly."),who=A,show={'print_on':['Yes']},note="The PO receipt label ships as the literal words 'Default Text'.")
q('print_default',s,"Which printer and how many copies should be the default?","",['PRINT_Default_Printer','PRINT_Default_NumOfPrints'],f=dict(label='Print defaults',multi=[('PRINT_Default_Printer','Default printer name',''),('PRINT_Default_NumOfPrints','Copies','1')],eff="Users see these values filled in and can change them."),show={'print_on':['Yes']},note="Both ship as the literal words 'Default Text'.")
q('print_ok',s,"Should the app confirm that a label was sent to print?","",'APP_Show_Printing_Success',o=YN("A print confirmation is shown.","No print confirmation is shown.","Y","N"),show={'print_on':['Yes']})
q('print_save',s,"Should printed labels be kept so they can be printed again?","",'PRINT_Save_for_Reprint',o=YN("Each label is saved and can be printed again in the Label Reprint app.","Labels are not saved, so the Label Reprint app has nothing to show.","On","Off"),show={'print_on':['Yes']})
q('print_days',s,"How many days should saved labels be kept?","",'PRINT_Reprint_Save_Days',f=dict(label='Days',ph='30',type='number',min=1,max=3650,step=1,eff="Labels older than this are no longer kept for reprinting."),show={'print_on':['Yes'],'print_save':['Yes']},note="Ships as the literal words 'Default Text', so a number is needed.")
q('print_server',s,"How does the platform reach the print server?","",['EPP_DFLT_SITE','EPP_LABEL_FOLDER','EPP_DOMAIN','PRINT_Table_Insert_Wait_Time'],f=dict(label='Print server',multi=[('EPP_DFLT_SITE','Printer site','defaultSite'),('EPP_LABEL_FOLDER','Label folder',''),('EPP_DOMAIN','Domain',''),('PRINT_Table_Insert_Wait_Time','Wait time when saving a print record','')],eff="Print jobs go to this site and folder.",blank=True),who=A,show={'print_on':['Yes']},note="The print server user name and password are not collected here. An administrator types them into the platform directly.")
for x in Q:
    if x['id']=='print_on':
        x['el']=['APP_Print_Label_Flag','APP_Default_Printing_Setup','JDE_Print_Label']
        x['o']=[("Yes, through the Enterprise Printing Platform","Labels are sent to the print server by web service.",{'APP_Print_Label_Flag':'On','APP_Default_Printing_Setup':'W','JDE_Print_Label':'On'}),
        ("Yes, by writing print records to a table","A record is written to table FD3N920 and a separate process prints it.",{'APP_Print_Label_Flag':'On','APP_Default_Printing_Setup':'T','JDE_Print_Label':'On'}),
        ("Yes, another way","The apps are marked for custom printing. This needs development work before labels print.",{'APP_Print_Label_Flag':'On','APP_Default_Printing_Setup':'O','JDE_Print_Label':'On'}),
        ("No","No label prompts are shown and nothing is printed.",{'APP_Print_Label_Flag':'Off','APP_Default_Printing_Setup':'N','JDE_Print_Label':'Off'})]
PY=["Yes, through the Enterprise Printing Platform","Yes, by writing print records to a table","Yes, another way"]
for x in Q:
    if x['show'] and 'print_on' in x['show']: x['show']['print_on']=PY[:1] if x['id']=='print_server' else PY

# ===== corrections verified against installed app logic (2026-12-29) =====
import json as _j
_C=_j.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'catalogue.json')))
# settings no installed app acts on in this release: not asked
NOEFFECT={'xref':'Accepting supplier, customer or UPC codes in place of your item number','barcode2d':'Splitting one barcode into several fields','barcode_sep':None,'fmt_cost':'Choosing how many decimals costs show','inq_display':'Choosing whether inquiries show on-hand or available quantity','xfer_from':'A separate From-branch prompt for transfers','av_wo':'Choosing on-hand or available as the limit for work order issues','pick_list':'Choosing between a pick list and line-by-line picking','lpn_full':'Processing a full plate in one step as a setting','lpn_tolpn':'A setting to prompt for the To plate','lpn_from':'A setting to prompt for the From location on plate moves','lpn_toloc':'A setting to prompt for the To location on plate receipts'}
Q[:]=[x for x in Q if x['id'] not in NOEFFECT]
B={x['id']:x for x in Q}
def drop(i,*e):
    x=B[i];x['el']=[k for k in x['el'] if k not in e];x['f']['multi']=[m for m in x['f']['multi'] if m[0] not in e]
drop('divisors','JDE_PRICE_DECIMALS');drop('rr_setup','JDE_PO_RT_CODE');drop('wo_versions','JDE_MFG_WO_VERSION');drop('rma_jde','JDE_RMA_ORDERSTATUS')
B['rr_setup']['q']="Which JDE version should receipt routing moves use?";B['rr_setup']['f']['eff']="Route moves post with this version's processing options."
B['divisors']['note']="Check these against real JDE records before go-live. The cost divisor is used for PO approval order totals."
B['lpn_format'].update(q="What prefix should plate numbers have?",el=['LPN_ChildLPNPrefix','LPN_LPPrefix'],o=None,show={'lpn_on':['Yes']},note="The rest of the number is a date and a running number. Changing that pattern needs development in this release.",
  f=dict(label='Prefixes',multi=[('LPN_ChildLPNPrefix','Plate prefix','CILPN'),('LPN_LPPrefix','Prefix used in positive adjustments','CILPN')],eff="Plate numbers start with these characters. Normally both are the same."))
B['lpn_parentprefix']['note']=None
for i in('branch_type','print_labels','print_default','print_days'): B[i]['note']=None
B['branch_type']['o'][0]=("No, show all branches","The branch lookup is not filtered."," ")
B['print_default']['note']="The printer is normally set for each user or device. Add an exception for each one."
B['fmt_price']['q']="How many decimals should prices show in PO approval?"
B['success']['why']="A confirmation reassures new users. Fast, repetitive work may not need it."
B['wo_unplanned']['o']=YN("A button lets the user issue a component that is not on the list.","Only components on the parts list can be issued.","Y","N")
B['whs_lpn']['show']={'lpn_on':['Yes']}
B['av_adj'].update(q='When an adjustment takes stock out, what is the limit?',note='License plate issues and transfers follow this answer as well.')
# known defects: the app tests for a value that the setting never stores
_d=lambda a:"Known product issue in this release: "+a+" checks for a value this setting never stores, so the choice may not take effect there until the app is corrected."
_p=lambda a:"Known product issue in this release: "+a+" check for the right value in some steps and for a value this setting never stores in others, so part of the behaviour may not follow this answer until the app is corrected."
B['lpn_on']['flag']=_d("License plate inventory issue")+" License plate PO receipt, cycle count, reclassification and customer returns have the same fault in some steps only."
B['lpn_menu']['flag']=_d("the transfer, positive adjustment and work order issue reversal apps for license plates each")+" License plate receipt routing has the same fault in some steps only."
B['lpn_parentonly']['flag']=_d("License plate transfer and work order issue reversal each")
B['lpn_parentconf']['flag']=_d("License plate work order completion")
B['listreturn']['flag']=_d("Kanban check-in and check-out each")
B['lpn_store']['flag']="Known product issue in this release: the serial search and plate quantity lookups check for a value this setting never stores. License plate transfer, the plate item lookup and the count plate prompt do so in some steps."
B['lpn_auto']['flag']=_p("License plate PO receipt and customer returns")
B['lpn_ccparent']['flag']="Known product issue in this release: license plate cycle count checks for the right value in some steps and for a value this setting never stores in others, so part of the count may not follow this answer until the app is corrected."
def _fix(k,v):
    c=_C[k]
    if c['type']=='Switch':
        on,off=[_j.loads(c['extra'][x]) for x in('onvalue','offvalue')]
        if v not in(on,off): return on if v in('On','Y','1') else off
    return v
for x in Q:
    e=x['el'] if isinstance(x['el'],list) else [x['el']]
    if x['o']:
        n=[]
        for l,f,v in x['o']:
            v={k:(y if k in('ask','ask2','label','ph','mirror') else _fix(k,y)) for k,y in v.items()} if isinstance(v,dict) else _fix(e[0],v)
            n.append((l,f,v))
        x['o']=n
    if x['f']:
        if x['f'].get('multi'): x['f']['multi']=[(a,b,_C[a]['default'].strip()) if _C[a]['default']!='Default Text' else (a,b,'') for a,b,c in x['f']['multi']]

NOEFFECT['adhoc']='Printing a brand new label on request from the Label Reprint app'
B=None
NOTASKED=[v for v in NOEFFECT.values() if v]
