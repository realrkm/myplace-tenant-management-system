import anvil.secrets
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from datetime import datetime, timedelta
import anvil.tz
import anvil.secrets
from anvil.pdf import PDFRenderer


@anvil.server.callable
def get_stats():
  app_tables.tbl_stats.add_row(AccessedVia=anvil.server.context.client.type, 
                               Location=str(anvil.server.context.client.location),
                               LoggedDate=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT',
                               User=anvil.users.get_user()['email'])
  
  
@anvil.server.callable
def checkDuplicateHouseDetails(houseNo):
  for row in app_tables.tbl_housedetails.search():
    if row['HouseNo'] == houseNo:
      return houseNo
    
    
@anvil.server.callable
def checkDuplicateTokenNo(tokenNo):
  for row in app_tables.tbl_housedetails.search():
    if row['TokenNo'] == tokenNo:
      return tokenNo    
    
    
@anvil.server.callable
def checkDuplicateWaterMeterNo(waterMeterNo):
  for row in app_tables.tbl_housedetails.search(User=anvil.users.get_user()):
    if row['WaterMeterNo'] == waterMeterNo:
      return waterMeterNo
    
@anvil.server.callable
@anvil.tables.in_transaction
def addHouseDetails(houseNo, tokenNo, waterMeterNo, rentAmount, rentDeposit, waterPerM3, waterDeposit, garbage):
  app_tables.tbl_housedetails.add_row(HouseNo=houseNo,TokenNo=tokenNo, WaterMeterNo=waterMeterNo, RentAmount=rentAmount, RentDeposit=rentDeposit, WaterPerM3=waterPerM3, WaterDeposit=waterDeposit, Garbage=garbage, User=anvil.users.get_user(), DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT', Vacant="Yes")

@anvil.server.callable
def select_house():
  return app_tables.tbl_housedetails.search(User=anvil.users.get_user())

@anvil.server.callable
def select_edithouse(houseno):
  return app_tables.tbl_housedetails.get(User=anvil.users.get_user(), HouseNo=houseno)

@anvil.server.callable
def select_VacantHouses():
  return app_tables.tbl_housedetails.search(User=anvil.users.get_user(), Vacant='Yes')

@anvil.server.callable
@anvil.tables.in_transaction
def updateHouseDetails(updatehousedetails, houseNo, tokenNo, waterMeterNo, rentAmount, rentDeposit, waterPerM3, waterDeposit, garbage, vacant):
  updatehousedetails.update(HouseNo=houseNo,
                            TokenNo=tokenNo,
                            WaterMeterNo=waterMeterNo, 
                            RentAmount=rentAmount, 
                            RentDeposit=rentDeposit,
                            WaterPerM3=waterPerM3, 
                            WaterDeposit=waterDeposit, 
                            Garbage=garbage, 
                            User=anvil.users.get_user(), 
                            DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT',
                            Vacant=vacant)

@anvil.server.callable
def ChangeVacantHouseToNo(HouseNoRow, newStatus):
  HouseNoRow.update(Vacant=newStatus)

@anvil.server.callable
@anvil.tables.in_transaction
def addTenantDetails(TenantName,IDPP,Mobile,Email,Size,Kin,Phone,Relationship,WorkPlace,Position,Address,Code,Town,Tel,DateAssigned, HouseNo):
  app_tables.tbl_tenants.add_row( TenantName=anvil.secrets.encrypt_with_key('encryption_key',TenantName),
                                 IDPPNo=anvil.secrets.encrypt_with_key('encryption_key',IDPP),
                                 Mobile=anvil.secrets.encrypt_with_key('encryption_key',Mobile),
                                 Email=anvil.secrets.encrypt_with_key('encryption_key',Email),
                                 FamilySize=Size,
                                 KinName=anvil.secrets.encrypt_with_key('encryption_key',Kin),
                                 KinPhone=anvil.secrets.encrypt_with_key('encryption_key',Phone),
                                 Relationship=Relationship,
                                 WorkPlace=anvil.secrets.encrypt_with_key('encryption_key',WorkPlace),
                                 Position=Position,
                                 Address=anvil.secrets.encrypt_with_key('encryption_key',Address),
                                 Code=anvil.secrets.encrypt_with_key('encryption_key',Code),
                                 Town=Town,
                                 Tel=anvil.secrets.encrypt_with_key('encryption_key',Tel),
                                 DateAssigned=DateAssigned, 
                                 House=HouseNo, 
                                 User=anvil.users.get_user(), 
                                 DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT',
                                 Archived=False)
  
  #Update house vacant to No
  ChangeVacantHouseToNo(HouseNo, "No")
  
  
@anvil.server.callable
def check_DuplicateTenantMobile(Mobile):
  for row in app_tables.tbl_tenants.search(User=anvil.users.get_user()):
    if row['Mobile'] == Mobile:
      return Mobile


@anvil.server.callable
def select_tenant():
  decrypted = []
  for x in app_tables.tbl_tenants.search(User=anvil.users.get_user(), Archived=False):
    decrypted.append({'House':x['House']['HouseNo'],
             'DateAssigned':x['DateAssigned'].strftime("%d-%m-%y"), 
             'TenantName':anvil.secrets.decrypt_with_key('encryption_key',x['TenantName']),
             'IDPPNo':anvil.secrets.decrypt_with_key('encryption_key',x['IDPPNo']),
             'Mobile':anvil.secrets.decrypt_with_key('encryption_key',x['Mobile']),
             'Email':anvil.secrets.decrypt_with_key('encryption_key',x['Email']),
             'FamilySize':x['FamilySize'],
             'KinName':anvil.secrets.decrypt_with_key('encryption_key',x['KinName']),
             'KinPhone':anvil.secrets.decrypt_with_key('encryption_key',x['KinPhone']),
             'Relationship':x['Relationship'],
             'WorkPlace':anvil.secrets.decrypt_with_key('encryption_key',x['WorkPlace']),
             'Position':x['Position'],
             'Address':anvil.secrets.decrypt_with_key('encryption_key',x['Address']),
             'Code':anvil.secrets.decrypt_with_key('encryption_key',x['Code']),
             'Town':x['Town'],
             'Tel':anvil.secrets.decrypt_with_key('encryption_key',x['Tel'])})
  return decrypted
 
@anvil.server.callable
def select_archivedtenant():
  decrypted = []
  for x in app_tables.tbl_tenants.search(User=anvil.users.get_user(), Archived=True):
    decrypted.append({'House':x['House']['HouseNo'],
             'DateAssigned':x['DateAssigned'].strftime("%d-%m-%y"), 
             'TenantName':anvil.secrets.decrypt_with_key('encryption_key',x['TenantName']),
             'IDPPNo':anvil.secrets.decrypt_with_key('encryption_key',x['IDPPNo']),
             'Mobile':anvil.secrets.decrypt_with_key('encryption_key',x['Mobile']),
             'Email':anvil.secrets.decrypt_with_key('encryption_key',x['Email']),
             'FamilySize':x['FamilySize'],
             'KinName':anvil.secrets.decrypt_with_key('encryption_key',x['KinName']),
             'KinPhone':anvil.secrets.decrypt_with_key('encryption_key',x['KinPhone']),
             'Relationship':x['Relationship'],
             'WorkPlace':anvil.secrets.decrypt_with_key('encryption_key',x['WorkPlace']),
             'Position':x['Position'],
             'Address':anvil.secrets.decrypt_with_key('encryption_key',x['Address']),
             'Code':anvil.secrets.decrypt_with_key('encryption_key',x['Code']),
             'Town':x['Town'],
             'Tel':anvil.secrets.decrypt_with_key('encryption_key',x['Tel'])})
  return decrypted

@anvil.server.callable
@anvil.tables.in_transaction
def updateTenantDetails(updateTenants, TenantName,IDPP,Mobile,Email,Size,Kin,Phone,Relationship,WorkPlace,Position,Address,Code,Town,Tel,DateAssigned, HouseNo):  
  row = app_tables.tbl_tenants.search(User=anvil.users.get_user())
  for x in row:
    if anvil.secrets.decrypt_with_key('encryption_key',x['IDPPNo']) == IDPP:
      x['TenantName']=anvil.secrets.encrypt_with_key('encryption_key',TenantName)
      x['IDPPNo']=anvil.secrets.encrypt_with_key('encryption_key',IDPP)
      x['Mobile']=anvil.secrets.encrypt_with_key('encryption_key',Mobile)
      x['Email']=anvil.secrets.encrypt_with_key('encryption_key',Email)
      x['FamilySize']=Size
      x['KinName']=anvil.secrets.encrypt_with_key('encryption_key',Kin)
      x['KinPhone']=anvil.secrets.encrypt_with_key('encryption_key',Phone)
      x['Relationship']=Relationship
      x['WorkPlace']=anvil.secrets.encrypt_with_key('encryption_key',WorkPlace)
      x['Position']=Position
      x['Address']=anvil.secrets.encrypt_with_key('encryption_key',Address)
      x['Code']=anvil.secrets.encrypt_with_key('encryption_key',Code)
      x['Town']=Town
      x['Tel']=anvil.secrets.encrypt_with_key('encryption_key',Tel)
      x['DateAssigned']=DateAssigned 
      x['House']=HouseNo
      x['User']=anvil.users.get_user()
      x['DateCreated']=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT'
      x['Archived']=False


@anvil.server.callable
def get_previousReading(tenantrow):
  MaxDate = []
  rowWaterBill = app_tables.tbl_waterbill.search(User=anvil.users.get_user())
  for w in rowWaterBill:
    if anvil.secrets.decrypt_with_key('encryption_key',w['Tenant']['IDPPNo']) == tenantrow['IDPPNo']:
      MaxDate.append(w['DateBilled'])
  
  for w in rowWaterBill:
    if anvil.secrets.decrypt_with_key('encryption_key',w['Tenant']['IDPPNo']) == tenantrow['IDPPNo'] and w['DateBilled'] == max(MaxDate):
      return w['CurrentReading']
 
@anvil.server.callable
def storeWaterBillReceipt(house, period, current, previous, consumption, total):
  for x in app_tables.tbl_waterbillreceipt.search(User=anvil.users.get_user()):
    x.delete()
    
  app_tables.tbl_waterbillreceipt.add_row(House=house,
                                          Period=period,
                                          CurrentReading=current,
                                          PreviousReading=previous,
                                          Consumption=consumption, Total=total, User=anvil.users.get_user())
  

@anvil.server.callable
def waterbillPDF():
  return app_tables.tbl_waterbillreceipt.search(User=anvil.users.get_user())

@anvil.server.callable
def checkWaterBillExists(tenantrow,dateassigned ):
  row = app_tables.tbl_tenants.search(User=anvil.users.get_user())
  for x in row:
    if anvil.secrets.decrypt_with_key('encryption_key',x['IDPPNo']) == tenantrow['IDPPNo']:
      for w in app_tables.tbl_waterbill.search(User=anvil.users.get_user(), DateBilled=dateassigned, Tenant=x):
        return True
      
        
@anvil.server.callable
@anvil.tables.in_transaction
def addWaterBill(dateassigned, tenantrow, previous, current, total):
  row = app_tables.tbl_tenants.search(User=anvil.users.get_user())
  for x in row:
    if anvil.secrets.decrypt_with_key('encryption_key',x['IDPPNo']) == tenantrow['IDPPNo']:
      
      #Ignore water bill entries for same date and tenant
      app_tables.tbl_waterbill.add_row(DateBilled=dateassigned, Tenant=x, PreviousReading=previous, CurrentReading=current, TotalConsumption=total,User=anvil.users.get_user(), DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT')
      
      #Add water bill receipt details
      storeWaterBillReceipt(tenantrow['House'], dateassigned.strftime("%B") + "  " + dateassigned.strftime("%Y"), current, previous, current - previous, total)
      
      #Generate pdf receipt
      media_object = PDFRenderer(filename=tenantrow['TenantName'] + "-" + "Water bill" + "-" + str(dateassigned),page_size='A4',landscape=False,margins=1.0,quality='default',scale=1.0).render_form('frm_WaterBillReceipt')
      return media_object

@anvil.server.callable
def exportWaterBillTemplate():
  media_object = PDFRenderer(filename="Water Bill Template",page_size='A4',landscape=False,margins=1.0,quality='default',scale=1.0).render_form('frm_WaterBillTemplate')
  return media_object

@anvil.server.callable
def getWaterBillTenant(tenant):
  sortedDate = []
  for x in app_tables.tbl_tenants.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key',x['TenantName']) == tenant['TenantName']:
      for w in sorted([(v['DateBilled'], v) for v in app_tables.tbl_waterbill.search(User=anvil.users.get_user(),Tenant=x)], reverse=True):
        sortedDate.append(str(w[0]))
        
  return sortedDate

@anvil.server.callable
def getWaterBillValues(tenant, dateBilled):
  for x in app_tables.tbl_tenants.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key',x['TenantName']) == tenant['TenantName']:
      return app_tables.tbl_waterbill.search(User=anvil.users.get_user(),Tenant=x, DateBilled=dateBilled)
  
@anvil.server.callable
@anvil.tables.in_transaction
def updateWaterBill(waterReadingRow, dateBilled, tenant, previous, current, total):
  for x in app_tables.tbl_tenants.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key',x['TenantName']) == tenant['TenantName']:
      for w in waterReadingRow:
        w['DateBilled'] = dateBilled
        w['Tenant'] = x
        w['PreviousReading'] = previous
        w['CurrentReading'] = current
        w['TotalConsumption'] = total       
        w['User'] = anvil.users.get_user()
        w['DateCreated'] = (datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT'
    
      #Add water bill receipt details
      storeWaterBillReceipt(x['House']['HouseNo'], dateBilled.strftime("%B") + "  " + dateBilled.strftime("%Y"), current, previous, current - previous, total)
      
      #Generate pdf receipt
      media_object = PDFRenderer(filename=tenant['TenantName'] + "-" + "Water bill" + "-" + str(dateBilled),page_size='A4',landscape=False,margins=1.0,quality='default',scale=1.0).render_form('frm_WaterBillReceipt')
      return media_object

@anvil.server.callable
def getHouseDetails(tenant):
  for x in app_tables.tbl_tenants.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key', x['TenantName']) == tenant['TenantName']:
      #Get house details
      return x['House']

@anvil.server.callable
def checkPaymentDateExists(paymentDate, tenant):
  for x in app_tables.tbl_payments.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']) == tenant['TenantName'] and x['PaymentDate'] == paymentDate:
      return True
    
@anvil.server.callable
def getTenantPaymentDetails(tenant):
  #Return outstanding balance, if tenant exists in the tbl_payments and don't display deposit details
  for x in app_tables.tbl_payments.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']) == tenant['TenantName']:
      #Get outstanding balance(if any) for earlier payments made by the tenant
      balance = 0
      for v in app_tables.tbl_tenants.search(User=anvil.users.get_user()):
        if anvil.secrets.decrypt_with_key('encryption_key',v['TenantName']) == tenant['TenantName']:
          for w in app_tables.tbl_payments.search(User=anvil.users.get_user(), Tenant=v):
            
            if w['RentDepositBal'] is not None:
              balance += w['RentDepositBal']
              
            if w['WaterDepositBal'] is not None:
              balance += w['WaterDepositBal']
              
            if w['RentBal'] is not None:
              balance += w['RentBal']  
            
            if w['WaterBal'] is not None:
              balance += w['WaterBal']
              
            if w['GarbageBal'] is not None:
              balance += w['GarbageBal']
            
      return balance
    else:
      return None
    
@anvil.server.callable
def getWaterConsumption(tenant):
  MaxConsumptionDate = []
  for x in app_tables.tbl_waterbill.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']) == tenant['TenantName']:
      MaxConsumptionDate.append(x['DateBilled'])
      
  for w in app_tables.tbl_waterbill.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key',w['Tenant']['TenantName']) == tenant['TenantName'] and w['DateBilled'] == max(MaxConsumptionDate):
      return w['TotalConsumption']
    
@anvil.server.callable
def getPaymentReceipt(receiptNo, balance, paymentDate, tenant,rentDeposit,rentDepositPaid, 
                        rentDepositBal,waterDeposit, waterDepositPaid, 
                        waterDepositBal, rentDue,rentPaid, 
                        rentBal, waterDue, waterPaid, 
                        waterBal, garbageDue, garbagePaid, 
                        garbageBal,tenancyAgreement,repairs,penalty):
  
  for x in app_tables.tbl_paymentreceipts.search(User= anvil.users.get_user()):
    x.delete()
    
  app_tables.tbl_paymentreceipts.add_row(ReceiptNo = receiptNo, BalanceBF=balance, PaymentDate=paymentDate,Tenant=tenant,
                                      RentDeposit=rentDeposit,RentDepositPaid=rentDepositPaid, RentDepositBal=rentDepositBal, 
                                      WaterDeposit=waterDeposit, WaterDepositPaid=waterDepositPaid, WaterDepositBal=waterDepositBal, 
                                      RentDue=rentDue, RentPaid=rentPaid, RentBal=rentBal,
                                      WaterDue=waterDue, WaterPaid=waterPaid, WaterBal=waterBal,
                                      GarbageDue=garbageDue, GarbagePaid=garbagePaid, GarbageBal=garbageBal, 
                                      TenancyAgreement=tenancyAgreement, Repairs=repairs, Penalty=penalty, User= anvil.users.get_user())
  
@anvil.server.callable
@anvil.tables.in_transaction
def addPaymentDetails(paymentDate, tenant,rentDeposit,rentDepositPaid, 
                        rentDepositBal,waterDeposit, waterDepositPaid, 
                        waterDepositBal, rentDue,rentPaid, 
                        rentBal, waterDue, waterPaid, 
                        waterBal, garbageDue, garbagePaid, 
                        garbageBal,tenancyAgreement,repairs,penalty):
  
  
  MaxReceiptNo = []
  
  if len(app_tables.tbl_payments.search(User=anvil.users.get_user())) == 0:
    receiptNo = 1
  #Get maximum receipt number
  else:
    for w in app_tables.tbl_payments.search(User=anvil.users.get_user()):
      MaxReceiptNo.append(w['ReceiptNo'])
    
    receiptNo = max(MaxReceiptNo) + 1  
    
  for x in app_tables.tbl_tenants.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key',x['TenantName']) == tenant['TenantName']:
      
      #Get outstanding balance(if any) for earlier payments made by the tenant
      balance = 0
      for w in app_tables.tbl_payments.search(User=anvil.users.get_user(), Tenant=x):
        
        if w['RentDepositBal'] is not None:
          balance += w['RentDepositBal']
          
        if w['WaterDepositBal'] is not None:
          balance += w['WaterDepositBal']
          
        if w['RentBal'] is not None:
          balance += w['RentBal']  
        
        if w['WaterBal'] is not None:
          balance += w['WaterBal']
          
        if w['GarbageBal'] is not None:
          balance += w['GarbageBal']
        
        
      app_tables.tbl_payments.add_row(ReceiptNo = receiptNo, PaymentDate=paymentDate,Tenant=x,
                                      RentDeposit=rentDeposit,RentDepositPaid=rentDepositPaid, RentDepositBal=rentDepositBal, 
                                      WaterDeposit=waterDeposit, WaterDepositPaid=waterDepositPaid, WaterDepositBal=waterDepositBal, 
                                      RentDue=rentDue, RentPaid=rentPaid, RentBal=rentBal,
                                      WaterDue=waterDue, WaterPaid=waterPaid, WaterBal=waterBal,
                                      GarbageDue=garbageDue, GarbagePaid=garbagePaid, GarbageBal=garbageBal, 
                                      TenancyAgreement=tenancyAgreement, Repairs=repairs, Penalty=penalty, 
                                      User=anvil.users.get_user(),DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT')
      
 
      #Add payment receipt details
      getPaymentReceipt(receiptNo, balance, paymentDate,tenant['TenantName'],rentDeposit,rentDepositPaid, 
                        rentDepositBal,waterDeposit, waterDepositPaid, 
                        waterDepositBal, rentDue,rentPaid, 
                        rentBal, waterDue, waterPaid, 
                        waterBal, garbageDue, garbagePaid, 
                        garbageBal,tenancyAgreement,repairs,penalty)
      
      #Generate pdf receipt
      media_object = PDFRenderer(filename=tenant['TenantName']  + "-" + "Rent receipt" + "-" +str(paymentDate),page_size='A4',landscape=False,margins=1.0,quality='default',scale=1.0).render_form('frm_PaymentReceipt')
      return media_object

@anvil.server.callable
def exportPaymentReceipt():
  return app_tables.tbl_paymentreceipts.search(User=anvil.users.get_user())

@anvil.server.callable
def getTenantPaymentDates(tenant):
  unsortedDate = []
  for x in app_tables.tbl_tenants.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key',x['TenantName']) == tenant['TenantName']:
      for p in app_tables.tbl_payments.search(User=anvil.users.get_user(),Tenant=x):
        unsortedDate.append(p['PaymentDate'])
  
  sortedDate = []
  for x in unsortedDate:
    sortedDate.append(x.strftime('%Y-%m-%d'))
    
  sortedDate.sort()      
  return sortedDate
    
@anvil.server.callable
def getEditPaymentValues(tenant, paymentDate):
  for x in app_tables.tbl_tenants.search(User=anvil.users.get_user()):
    
    #Convert string date to datetime format
    paymentDate2 = datetime.strptime(paymentDate, '%Y-%m-%d')
    #Convert datetime to date
    paymentDate2 = paymentDate2.date()
    
    if anvil.secrets.decrypt_with_key('encryption_key',x['TenantName']) == tenant['TenantName']:
      return app_tables.tbl_payments.search(User=anvil.users.get_user(),Tenant=x, PaymentDate = paymentDate2)
    
@anvil.server.callable
@anvil.tables.in_transaction
def updatePaymentDetails(oldTenant, oldDate,
                        balance,receiptNo, paymentDate,
                        tenant, rentDeposit,
                        rentDepositPaid, rentDepositBal,
                        waterDeposit, waterDepositPaid,
                        waterDepositBal,rentDue,
                        rentPaid,rentBal,
                        waterDue, waterPaid,
                        waterBal, garbageDue,
                        garbagePaid, garbageBal,
                        tenancyAgreement, repairs,  penalty):
  
  #Convert string date to datetime format
  oldDate2 = datetime.strptime(oldDate, '%Y-%m-%d')
  #Convert datetime to date
  oldDate2 = oldDate2.date()
    
  for x in app_tables.tbl_payments.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']) == oldTenant['TenantName'] and x['PaymentDate'] == oldDate2:
      
      x['PaymentDate'] = paymentDate
      
      for v in app_tables.tbl_tenants.search(User=anvil.users.get_user()):
        if anvil.secrets.decrypt_with_key('encryption_key',v['TenantName']) == tenant['TenantName']:
          x['Tenant'] = v
      
      x['RentDeposit'] = rentDeposit
      x['RentDepositPaid'] = rentDepositPaid
      x['RentDepositBal'] = rentDepositBal
      
      x['WaterDeposit'] = waterDeposit
      x['WaterDepositPaid'] = waterDepositPaid
      x['WaterDepositBal'] = waterDepositBal
      
      x['RentDue'] = rentDue
      x['RentPaid'] = rentPaid
      x['RentBal'] = rentBal
      
      x['WaterDue'] = waterDue
      x['WaterPaid'] = waterPaid
      x['WaterBal'] = waterBal
      
      x['GarbageDue']= garbageDue
      x['GarbagePaid'] = garbagePaid
      x['GarbageBal'] = garbageBal
      
      x['TenancyAgreement'] = tenancyAgreement
      x['Repairs'] = repairs
      x['Penalty'] = penalty
      
      x['User'] =  anvil.users.get_user()
      x['DateCreated'] =(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT'
    
  #Add payment receipt details
  getPaymentReceipt(receiptNo, balance, paymentDate,tenant['TenantName'],rentDeposit,rentDepositPaid, 
                        rentDepositBal,waterDeposit, waterDepositPaid, 
                        waterDepositBal, rentDue,rentPaid, 
                        rentBal, waterDue, waterPaid, 
                        waterBal, garbageDue, garbagePaid, 
                        garbageBal,tenancyAgreement,repairs,penalty)
      
  #Generate pdf receipt
  media_object = PDFRenderer(filename=tenant['TenantName']  + "-" + "Rent receipt" + "-" +str(paymentDate),page_size='A4',landscape=False,margins=1.0,quality='default',scale=1.0).render_form('frm_PaymentReceipt')
  return media_object

@anvil.server.callable
def getVacateTenants():
  houseTenant = []
  
  for x in app_tables.tbl_tenants.search(User=anvil.users.get_user(), Archived=False):
    houseTenant.append({'House':x['House']['HouseNo'], 'TenantName': anvil.secrets.decrypt_with_key('encryption_key', x['TenantName']), 'IDPPNo':anvil.secrets.decrypt_with_key('encryption_key', x['IDPPNo'])})
    
  return houseTenant

@anvil.server.callable
def VacateTenant(idppno, house):
  for x in app_tables.tbl_tenants.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key', x['IDPPNo']) == idppno:
      x['Archived'] = True
      
  for w in app_tables.tbl_housedetails.search(User=anvil.users.get_user(), HouseNo=house):
    w['Vacant'] = 'Yes'

@anvil.server.callable
def select_waterbillfullreport(): #All tenants 
  decrypted = []
  for x in app_tables.tbl_waterbill.search(User=anvil.users.get_user()):
    decrypted.append({'DateBilled':x['DateBilled'], 
                        'Tenant': anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']),
                      'PreviousReading':x['PreviousReading'], 'CurrentReading':x['CurrentReading'],
                      'Units':x['CurrentReading'] - x['PreviousReading'], 'TotalConsumption':x['TotalConsumption']})
  return decrypted

@anvil.server.callable
def individualreport(tenant):
  for p in app_tables.tbl_individualreport.search(User=anvil.users.get_user()):
    p.delete()
    
  app_tables.tbl_individualreport.add_row(Tenant=tenant['TenantName'], User=anvil.users.get_user())
  
@anvil.server.callable
def select_waterbillindividualreport(tenant): 
  
  decrypted = []
  for x in app_tables.tbl_waterbill.search(User=anvil.users.get_user()):   
    if anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']) == tenant["TenantName"]:
      decrypted.append({'DateBilled':x['DateBilled'], 
                        'Tenant': anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']),
                      'PreviousReading':x['PreviousReading'], 'CurrentReading':x['CurrentReading'],
                      'Units':x['CurrentReading'] - x['PreviousReading'], 'TotalConsumption':x['TotalConsumption']})
  return decrypted

@anvil.server.callable
def select_waterbillindividualpdfreport(tenant): 
  
  decrypted = []
  for x in app_tables.tbl_waterbill.search(User=anvil.users.get_user()):   
    if anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']) == tenant:
      decrypted.append({'DateBilled':x['DateBilled'], 
                        'Tenant': anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']),
                      'PreviousReading':x['PreviousReading'], 'CurrentReading':x['CurrentReading'],
                      'Units':x['CurrentReading'] - x['PreviousReading'], 'TotalConsumption':x['TotalConsumption']})
  return decrypted

@anvil.server.callable
def checkSetTenant():
  return app_tables.tbl_individualreport.search(User=anvil.users.get_user())

@anvil.server.callable
@anvil.tables.in_transaction
def select_paymentfullreport():
  for p in app_tables.tbl_paymentreport.search(User=anvil.users.get_user()):
    p.delete()
    
  for x in app_tables.tbl_payments.search(User=anvil.users.get_user()):
    
    #Add fields with values
    if x['RentDeposit'] is not None and x['RentDepositPaid'] is not None:
      app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                          Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Rent Deposit",
                                          AmountDue=x['RentDeposit'],AmountPaid=x['RentDepositPaid'],
                                          Balance=x['RentDepositBal'], User=anvil.users.get_user())
      
    if x['WaterDeposit'] is not None and x['WaterDepositPaid'] is not None:
      app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                          Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Water Deposit",
                                          AmountDue=x['WaterDeposit'],AmountPaid=x['WaterDepositPaid'],
                                          Balance=x['WaterDepositBal'],User=anvil.users.get_user())
    
    if x['RentDue'] is not None and x['RentPaid'] is not None:
      app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                          Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Rent",
                                          AmountDue=x['RentDue'],AmountPaid=x['RentPaid'],
                                          Balance=x['RentBal'],User=anvil.users.get_user())
  
    if x['WaterDue'] is not None and x['WaterPaid'] is not None:
      app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                          Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Water",
                                          AmountDue=x['WaterDue'],AmountPaid=x['WaterPaid'],
                                          Balance=x['WaterBal'],User=anvil.users.get_user())
    
    if x['GarbageDue'] is not None and x['GarbagePaid'] is not None:
      app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                          Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Garbage",
                                          AmountDue=x['GarbageDue'],AmountPaid=x['GarbagePaid'],
                                          Balance=x['GarbageBal'],User=anvil.users.get_user())
    
    if x['TenancyAgreement'] is not None:
      app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                          Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Tenancy Agreement",
                                          AmountDue=x['TenancyAgreement'],AmountPaid=x['TenancyAgreement'],
                                          Balance=0,User=anvil.users.get_user())
    
    if x['Repairs'] is not None:
      app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                          Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Repairs",
                                          AmountDue=x['Repairs'],AmountPaid=x['Repairs'],
                                          Balance=0,User=anvil.users.get_user())
    if x['Penalty'] is not None:
      app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                          Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Repairs",
                                          AmountDue=x['Repairs'],AmountPaid=x['Repairs'],
                                          Balance=0,User=anvil.users.get_user())
  
  return app_tables.tbl_paymentreport.search(User=anvil.users.get_user())

@anvil.server.callable
@anvil.tables.in_transaction
def select_paymentindividualreport(tenant):
  for p in app_tables.tbl_paymentreport.search(User=anvil.users.get_user()):
    p.delete()
 
  for x in app_tables.tbl_payments.search(User=anvil.users.get_user()):
    if anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']) == tenant['TenantName']:
      #Add fields with values
      if x['RentDeposit'] is not None and x['RentDepositPaid'] is not None:
        app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                            Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Rent Deposit",
                                            AmountDue=x['RentDeposit'],AmountPaid=x['RentDepositPaid'],
                                            Balance=x['RentDepositBal'],User=anvil.users.get_user())
        
      if x['WaterDeposit'] is not None and x['WaterDepositPaid'] is not None:
        app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                            Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Water Deposit",
                                            AmountDue=x['WaterDeposit'],AmountPaid=x['WaterDepositPaid'],
                                            Balance=x['WaterDepositBal'],User=anvil.users.get_user())
      
      if x['RentDue'] is not None and x['RentPaid'] is not None:
        app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                            Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Rent",
                                            AmountDue=x['RentDue'],AmountPaid=x['RentPaid'],
                                            Balance=x['RentBal'],User=anvil.users.get_user())
    
      if x['WaterDue'] is not None and x['WaterPaid'] is not None:
        app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                            Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Water",
                                            AmountDue=x['WaterDue'],AmountPaid=x['WaterPaid'],
                                            Balance=x['WaterBal'],User=anvil.users.get_user())
      
      if x['GarbageDue'] is not None and x['GarbagePaid'] is not None:
        app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                            Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Garbage",
                                            AmountDue=x['GarbageDue'],AmountPaid=x['GarbagePaid'],
                                            Balance=x['GarbageBal'],User=anvil.users.get_user())
      
      if x['TenancyAgreement'] is not None:
        app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                            Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Tenancy Agreement",
                                            AmountDue=x['TenancyAgreement'],AmountPaid=x['TenancyAgreement'],
                                            Balance=0,User=anvil.users.get_user())
      
      if x['Repairs'] is not None:
        app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                            Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Repairs",
                                            AmountDue=x['Repairs'],AmountPaid=x['Repairs'],
                                            Balance=0,User=anvil.users.get_user())
      if x['Penalty'] is not None:
        app_tables.tbl_paymentreport.add_row(PaymentDate=x['PaymentDate'],
                                            Tenant=anvil.secrets.decrypt_with_key('encryption_key',x['Tenant']['TenantName']), Item="Repairs",
                                            AmountDue=x['Repairs'],AmountPaid=x['Repairs'],
                                            Balance=0,User=anvil.users.get_user())
    
  return app_tables.tbl_paymentreport.search(User=anvil.users.get_user())

@anvil.server.callable
def fetchPaymentReport():
  return app_tables.tbl_paymentreport.search(User=anvil.users.get_user())

@anvil.server.callable
def ExportReport(report):
  #Generate pdf receipt
  if report == 'HouseReport':
    media_object = PDFRenderer(filename='House_Unit Details',page_size='A4',landscape=False,margins=1.0,quality='default',scale=1.0).render_form('frm_HouseReportPDF')
  elif report == 'TenantReport':
    media_object = PDFRenderer(filename='Tenant Details',page_size='A4',landscape=False,margins=1.0,quality='default',scale=1.0).render_form('frm_TenantReportPDF')
  elif report == 'WaterReport':
     media_object = PDFRenderer(filename='Water Details',page_size='A4',landscape=False,margins=1.0,quality='default',scale=1.0).render_form('frm_WaterBillReportPDF')
     for k in app_tables.tbl_individualreport.search(User=anvil.users.get_user()):
      k.delete()
  elif report == 'PaymentReport':
     media_object = PDFRenderer(filename='Payment Details',page_size='A4',landscape=False,margins=1.0,quality='default',scale=1.0).render_form('frm_PaymentReportPDF')
     for m in app_tables.tbl_paymentreport.search(User=anvil.users.get_user()):
      m.delete()
      
  return media_object  
  

      