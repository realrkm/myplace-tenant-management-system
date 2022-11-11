from ._anvil_designer import frm_WaterBillReportPDFTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime, timedelta
import anvil.tz


class frm_WaterBillReportPDF(frm_WaterBillReportPDFTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
 
    # Any code you write here will run when the form opens.
    if len(anvil.server.call_s('checkSetTenant')) == 0:
      self.repeating_panel_1.items = sorted(anvil.server.call('select_waterbillfullreport'),key=lambda k: k['DateBilled'])
      
    else:
      for x in anvil.server.call_s('checkSetTenant'):
        tenant = x['Tenant']
        
        self.repeating_panel_1.items = sorted(anvil.server.call('select_waterbillindividualpdfreport', tenant),key=lambda k: k['DateBilled'])
   
    self.refresh_data_bindings()
    self.label_2.text = (datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S")

