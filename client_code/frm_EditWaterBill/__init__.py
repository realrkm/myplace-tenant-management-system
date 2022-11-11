from ._anvil_designer import frm_EditWaterBillTemplate
from anvil import *
import anvil.users
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import datetime

class frm_EditWaterBill(frm_EditWaterBillTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    if anvil.server.call("select_tenant") != None:
      self.drop_down_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call("select_tenant")])
      self.drop_down_select_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call("select_tenant")])

  def date_billed_change(self, **event_args):
    if self.date_billed.date > datetime.date.today():
      alert("Future Dates Not Allowed", title="Future Date")
      self.date_billed.focus()
      self.date_billed.date = None
  def drop_down_select_tenants_change(self, **event_args):
    self.drop_down_Select_Date.enabled = True
    self.drop_down_Select_Date.items = anvil.server.call_s('getWaterBillTenant', self.drop_down_select_tenants.selected_value)
      
  def drop_down_Select_Date_change(self, **event_args):
    tenant = self.drop_down_select_tenants.selected_value
    
    if self.drop_down_Select_Date.selected_value is not None:
      dateBilled = self.drop_down_Select_Date.selected_value
        
      #Convert string date to datetime format
      dateBilled = datetime.datetime.strptime(dateBilled, '%Y-%m-%d')
      #Convert datetime to date
      dateBilled = dateBilled.date()
      
      for x in anvil.server.call('getWaterBillValues', tenant, dateBilled):
        self.date_billed.date = x['DateBilled']
        
        for w in self.drop_down_select_tenants.items:
          for v in w:
            if v == tenant['TenantName']:
              self.drop_down_tenants.selected_value = w[1]
        
        self.txt_PreviousReading.text = x['PreviousReading']
        self.txt_Current.text  = x['CurrentReading']
        self.txt_Units.text = x['CurrentReading'] - x['PreviousReading']
        self.txt_TotalConsumption.text = x['TotalConsumption']
  
  def txt_Current_change(self, **event_args):
    houseDetails = anvil.server.call_s('getHouseDetails', self.drop_down_tenants.selected_value)
    if self.txt_Current.text is not None and self.txt_Current.text > self.txt_PreviousReading.text:
      self.txt_Units.text = self.txt_Current.text - self.txt_PreviousReading.text
      self.txt_TotalConsumption.text = (self.txt_Current.text - self.txt_PreviousReading.text) * houseDetails['WaterPerM3']    
    else:
      self.txt_TotalConsumption.text = None

  def btn_Update_click(self, **event_args):
    DateAssigned = self.date_billed.date
    Tenant = self.drop_down_tenants.selected_value
    Previous = self.txt_PreviousReading.text
    Current = self.txt_Current.text
    Total = self.txt_TotalConsumption.text

    if DateAssigned is None:
      alert("Sorry, please enter date to proceed",title="Blank Field Found")
      self.date_billed.focus()
    elif Tenant is None:
      alert("Sorry, please select tenant to proceed",title="Blank Field Found")
      self.drop_down_tenants.focus()
    elif Current is None:
      alert("Sorry, please select enter current reading to proceed",title="Blank Field Found")
      self.txt_Current.focus()
    elif Current < Previous:
      alert("Sorry, previous reading is greater than current reading.",title="Wrong Entry")
      self.txt_Current.focus() 
    else:
      tenant = self.drop_down_select_tenants.selected_value
      dateBilled = self.drop_down_Select_Date.selected_value
      
      #Convert string date to datetime format
      dateBilled = datetime.datetime.strptime(dateBilled, '%Y-%m-%d')
      #Convert datetime to date
      dateBilled = dateBilled.date()
      
      rowToEdit = anvil.server.call('getWaterBillValues', tenant, dateBilled)
    
      pdf = anvil.server.call('updateWaterBill', rowToEdit, DateAssigned, Tenant, Previous, Current, Total)
      alert("Water bill updated and pdf receipt exported to Downloads folder")
      anvil.media.download(pdf)
      
      
      self.drop_down_select_tenants.selected_value = None
      self.drop_down_Select_Date.selected_value = None
      self.date_billed.date = None
      self.drop_down_tenants.selected_value = None
      self.txt_PreviousReading.text = None
      self.txt_Current.text = None
      self.txt_Units.text = None
      self.txt_TotalConsumption.text = None

      self.drop_down_select_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call("select_tenant")])
      self.drop_down_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call_s("select_tenant")])
      self.drop_down_Select_Date.enabled = False
      
  def btn_Close_click(self, **event_args):
    get_open_form().btn_Bills_click()

  

