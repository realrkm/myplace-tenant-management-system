from ._anvil_designer import frm_WaterBillReportTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class frm_WaterBillReport(frm_WaterBillReportTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    
    if anvil.server.call('select_waterbillfullreport') != None:
      self.repeating_panel_1.items = sorted(anvil.server.call('select_waterbillfullreport'),key=lambda k: k['DateBilled'])
      
    if anvil.server.call("select_tenant") != None:
      self.drop_down_select_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call("select_tenant")])
    
    self.data_grid_1.role ='wide'
    
    self.refresh_data_bindings()
    
  def drop_down_select_tenants_change(self, **event_args):
    self.repeating_panel_1.items = None
    
    tenant = self.drop_down_select_tenants.selected_value
    if tenant is not None and anvil.server.call('select_waterbillindividualreport', tenant) != None:
      self.repeating_panel_1.items = sorted(anvil.server.call('select_waterbillindividualreport', tenant),key=lambda k: k['DateBilled'])
      
  def button_1_click(self, **event_args):
    tenant = self.drop_down_select_tenants.selected_value
    if tenant is not None:
      anvil.server.call_s('individualreport', tenant)
  
    pdf = anvil.server.call('ExportReport', 'WaterReport')
    anvil.media.download(pdf)

 