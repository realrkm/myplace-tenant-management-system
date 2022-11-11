from ._anvil_designer import frm_WaterBillTemplate
from anvil import *
import anvil.users
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import datetime
from ..frm_EditWaterBill import frm_EditWaterBill

class frm_WaterBill(frm_WaterBillTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    if anvil.server.call("select_tenant") != None:
      self.drop_down_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call("select_tenant")])
      

  def date_billed_change(self, **event_args):
    if self.date_billed.date > datetime.date.today():
      alert("Future Dates Not Allowed", title="Future Date")
      self.date_billed.focus()
      self.date_billed.date = None
      self.drop_down_tenants.enabled = False
    else:
      self.drop_down_tenants.enabled = True
      
  def txt_Current_change(self, **event_args):
    houseDetails = anvil.server.call_s('getHouseDetails', self.drop_down_tenants.selected_value)
    if self.txt_Current.text is not None and self.txt_Current.text > self.txt_PreviousReading.text:
      self.txt_Units.text = (self.txt_Current.text - self.txt_PreviousReading.text)
      self.txt_TotalConsumption.text = (self.txt_Current.text - self.txt_PreviousReading.text) * houseDetails['WaterPerM3']    
    else:
      self.txt_TotalConsumption.text = None
      
  def btn_Save_click(self, **event_args):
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
      pdf = anvil.server.call('addWaterBill', DateAssigned, Tenant, Previous, Current, Total)
      alert("Water bill added and pdf receipt exported to Downloads folder")
      anvil.media.download(pdf)
      
      self.date_billed.date = None
      self.drop_down_tenants.selected_value = None
      self.txt_PreviousReading.text = None
      self.txt_Current.text = None
      self.txt_Units.text = None
      self.txt_TotalConsumption.text = None
    
      self.drop_down_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call("select_tenant")])
      
  def drop_down_tenants_change(self, **event_args):
    tenant = self.drop_down_tenants.selected_value
    
    if anvil.server.call('checkWaterBillExists', tenant, self.date_billed.date) == True:
      alert("Water bill entry exists for same date and tenant. Please edit details instead.",title="Duplicate Entries Found")
      self.date_billed.date = None
      self.txt_Units.text = None
      self.drop_down_tenants.selected_value = None
      self.date_billed.focus()
      self.drop_down_tenants.enabled = False
    else:  
      if anvil.server.call("get_previousReading", tenant) == None:
        self.txt_PreviousReading.text = 0
      elif anvil.server.call("get_previousReading", tenant) != None:
        self.txt_PreviousReading.text = anvil.server.call("get_previousReading", tenant)
      

  def btn_Edit_click(self, **event_args):
    """This method is called when the button is clicked"""
    get_open_form().load_component(frm_EditWaterBill())

  def link_1_click(self, **event_args):
    pdf = anvil.server.call('exportWaterBillTemplate')
    anvil.media.download(pdf)
      

  


