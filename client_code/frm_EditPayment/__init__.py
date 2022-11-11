from ._anvil_designer import frm_EditPaymentTemplate
from anvil import *
import anvil.users
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import datetime


class frm_EditPayment(frm_EditPaymentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    if anvil.server.call("select_tenant") != None:
      self.drop_down_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call("select_tenant")])
      self.drop_down_select_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call("select_tenant")])

  def btn_Edit_click(self, **event_args):
    get_open_form().btn_Payment_click()
  
  def drop_down_select_tenants_change(self, **event_args):
    self.drop_down_Select_Date.enabled = True
    self.drop_down_Select_Date.items = anvil.server.call_s('getTenantPaymentDates', self.drop_down_select_tenants.selected_value)
    
  def drop_down_Select_Date_change(self, **event_args):
    tenant = self.drop_down_select_tenants.selected_value
  
    if self.drop_down_Select_Date.selected_value is not None:
      for x in anvil.server.call('getEditPaymentValues', tenant, self.drop_down_Select_Date.selected_value):
        self.datePayment.date = x['PaymentDate']
        
        for w in self.drop_down_select_tenants.items:
          for v in w:
            if v == tenant['TenantName']:
              self.drop_down_tenants.selected_value = w[1]
        
        self.txt_rentDeposit.text = x['RentDeposit']
        self.txt_RentDepositPaid.text= x['RentDepositPaid']
        self.txt_RentDepositBal.text= x['RentDepositBal']

        self.txt_waterDeposit.text = x['WaterDeposit']
        self.txt_WaterDepositPaid.text= x['WaterDepositPaid']
        self.txt_WaterDepositBal.text= x['WaterDepositBal']
        
        self.txt_ReceiptNo.text = x['ReceiptNo']
        
        editingItemBalances = 0
        
        if anvil.server.call('getTenantPaymentDetails', tenant) > 0:
                    
          """
          NB: To get the balance before entry to be edited was entered, 
          less the individual item balances of the entry to be edited
          """
          
          if x['RentDepositBal'] is not None:
            editingItemBalances += x['RentDepositBal']
              
          if x['WaterDepositBal'] is not None:
            editingItemBalances += x['WaterDepositBal']
              
          if x['RentBal'] is not None:
            editingItemBalances += x['RentBal']  
            
          if x['WaterBal'] is not None:
            editingItemBalances += x['WaterBal']
              
          if x['GarbageBal'] is not None:
            editingItemBalances += x['GarbageBal']
            
          self.txt_Balance.text = anvil.server.call('getTenantPaymentDetails', tenant) - editingItemBalances
          if self.txt_Balance.text > 0:
            alert("Please note, outstanding balance has been added to rent due")
          
        self.txt_RentDue.text = x['RentDue'] 
        
        
        self.txt_RentPaid.text= x['RentPaid']
        self.txt_RentBal.text= x['RentBal']
        
        self.txt_WaterDue.text= x['WaterDue']
        self.txt_WaterPaid.text= x['WaterPaid']
        self.txt_WaterBal.text= x['WaterBal']
        
        self.txt_GarbageDue.text= x['GarbageDue']
        self.txt_GarbagePaid.text= x['GarbagePaid']
        self.txt_GarbageBal.text= x['GarbageBal']
        
        self.txt_tenancyagreement.text = x['TenancyAgreement']
        self.txt_Repairs.text= x['Repairs']
        self.txt_Penalty.text= x['Penalty']
       
  def datePayment_change(self, **event_args):
    if self.datePayment.date > datetime.date.today():
      alert("Future Dates Not Allowed", title="Future Date")
      self.datePayment.focus()
      self.datePayment.date = None

  def txt_RentDepositPaid_change(self, **event_args):
    if self.txt_RentDepositPaid.text is not None:
      self.txt_RentDepositBal.text = int(self.txt_rentDeposit.text) -  int(self.txt_RentDepositPaid.text)
    else:
      self.txt_RentDepositPaid.text = None
      self.txt_RentDepositBal.text = None

  def txt_WaterDepositPaid_change(self, **event_args):
    if self.txt_WaterDepositPaid.text is not None:
      self.txt_WaterDepositBal.text = int(self.txt_waterDeposit.text) - int(self.txt_WaterDepositPaid.text)
    else:
      self.txt_WaterDepositPaid.text = None
      self.txt_WaterDepositBal.text = None

  def txt_RentPaid_change(self, **event_args):
    if self.txt_RentPaid.text is not None:
      self.txt_RentBal.text = int(self.txt_RentDue.text) - int(self.txt_RentPaid.text)
    else:
      self.txt_RentPaid.text = None
      self.txt_RentBal.text = None

  def txt_WaterPaid_change(self, **event_args):
    if self.txt_WaterDue.text is not None and self.txt_WaterPaid.text is not None:
      self.txt_WaterBal.text = int(self.txt_WaterDue.text) - int(self.txt_WaterPaid.text)
    else:
      self.txt_WaterPaid.text = None
      self.txt_WaterBal.text = None

  def txt_GarbagePaid_change(self, **event_args):
    if self.txt_GarbagePaid.text is not None:
      self.txt_GarbageBal.text = int(self.txt_GarbageDue.text) - int(self.txt_GarbagePaid.text)
    else:
      self.txt_GarbagePaid.text = None
      self.txt_GarbageBal.text = None

  def btn_Update_click(self, **event_args):
    paymentDate = self.datePayment.date
    tenant = self.drop_down_tenants.selected_value
    balance=self.txt_Balance.text
    receiptNo = self.txt_ReceiptNo.text
    rentDeposit = self.txt_rentDeposit.text
    rentDepositPaid = self.txt_RentDepositPaid.text
    rentDepositBal = self.txt_RentDepositBal.text
    waterDeposit = self.txt_waterDeposit.text
    waterDepositPaid = self.txt_WaterDepositPaid.text
    waterDepositBal = self.txt_WaterDepositBal.text

    if self.txt_Balance.text is not None:
      rentDue = self.txt_RentDue.text - self.txt_Balance.text
    else:
      rentDue = self.txt_RentDue.text

    rentPaid = self.txt_RentPaid.text
    rentBal = rentDue - rentPaid
    waterDue = self.txt_WaterDue.text
    waterPaid = self.txt_WaterPaid.text
    waterBal = self.txt_WaterBal.text
    garbageDue = self.txt_GarbageDue.text
    garbagePaid = self.txt_GarbagePaid.text
    garbageBal = self.txt_GarbageBal.text
    tenancyAgreement = self.txt_tenancyagreement.text
    repairs = self.txt_Repairs.text
    penalty = self.txt_Penalty.text

    if paymentDate is None:
      alert("Sorry, please enter date to proceed",title="Blank Field Found")
      self.datePayment.focus()
    elif tenant is None:
      alert("Sorry, please select tenant to proceed",title="Blank Field Found")
      self.drop_down_tenants.focus()
    elif rentPaid is None:
      alert("Sorry, please enter rent paid to proceed",title="Blank Field Found")
      self.txt_RentPaid.focus()
    elif waterDue is not None and waterPaid is None:
      alert("Sorry, please enter water paid to proceed",title="Blank Field Found")
      self.txt_WaterPaid.focus()
    elif garbagePaid is None:
      alert("Sorry, please enter garbage paid to proceed",title="Blank Field Found")
      self.txt_GarbagePaid.focus()
    else:
      pdf = anvil.server.call('updatePaymentDetails',
                        self.drop_down_select_tenants.selected_value, 
                        self.drop_down_Select_Date.selected_value,
                        balance,receiptNo,
                        paymentDate,
                        tenant, rentDeposit,
                        rentDepositPaid, rentDepositBal,
                        waterDeposit, waterDepositPaid,
                        waterDepositBal,rentDue,
                        rentPaid,rentBal,
                        waterDue, waterPaid,
                        waterBal, garbageDue,
                        garbagePaid, garbageBal,
                        tenancyAgreement, repairs,  penalty)

      alert("Payment details updated and pdf receipt exported to Downloads folder")
      anvil.media.download(pdf)

      #Hidden txt_balance and receipt no
      self.txt_Balance.text = None
      self.txt_ReceiptNo.text = None
      
      self.drop_down_select_tenants.selected_value = None
      self.drop_down_Select_Date.selected_value = None
      
      self.datePayment.date = None
      self.drop_down_tenants.selected_value = None
      self.txt_rentDeposit.text = None
      self.txt_RentDepositPaid.text = None
      self.txt_RentDepositBal.text = None
      self.txt_waterDeposit.text = None
      self.txt_WaterDepositPaid.text = None
      self.txt_WaterDepositBal.text =None
      self.txt_RentDue.text = None
      self.txt_RentPaid.text = None
      self.txt_RentBal.text = None
      self.txt_WaterDue.text = None
      self.txt_WaterPaid.text = None
      self.txt_WaterBal.text = None
      self.txt_GarbageDue.text = None
      self.txt_GarbagePaid.text = None
      self.txt_GarbageBal.text = None
      self.txt_tenancyagreement.text = None
      self.txt_Repairs.text = None
      self.txt_Penalty.text = None
      
      self.drop_down_select_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call("select_tenant")])
      self.drop_down_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call("select_tenant")])
      self.card_DepositDetails.visible = True
      self.drop_down_Select_Date.enabled = False

  


  

