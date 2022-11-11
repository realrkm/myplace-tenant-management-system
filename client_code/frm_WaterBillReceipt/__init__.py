from ._anvil_designer import frm_WaterBillReceiptTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class frm_WaterBillReceipt(frm_WaterBillReceiptTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    for x in anvil.server.call('waterbillPDF'):
      self.txt_House.text = x['House']
      self.txt_Period.text = x['Period']
      self.txt_Current.text = x['CurrentReading']
      self.txt_Previous.text = x['PreviousReading']
      self.txt_Consumption.text = x['Consumption']
      self.txt_Total.text = x['Total']
      
      self.txt_House_copy.text = x['House']
      self.txt_Period_copy.text = x['Period']
      self.txt_Current_copy.text = x['CurrentReading']
      self.txt_Previous_copy.text = x['PreviousReading']
      self.txt_Consumption_copy.text = x['Consumption']
      self.txt_Total_copy.text = x['Total']
