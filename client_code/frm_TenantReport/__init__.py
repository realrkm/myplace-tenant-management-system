from ._anvil_designer import frm_TenantReportTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..frm_TenantArchivedReport import frm_TenantArchivedReport

class frm_TenantReport(frm_TenantReportTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    if anvil.server.call('select_tenant') != None:
      self.repeating_panel_1.items = sorted(anvil.server.call('select_tenant'),key=lambda k: k['House'])
      
    
    """
    Display horizontal scroll bar
    Added css code in theme.css
    You might find it useful to assign the Role at runtime so that all columns 
    of the Data Grid are displayed in the design view
    """
    
    self.data_grid_1.role = 'wide'
    self.refresh_data_bindings()
    
  def button_ExportToPDF_click(self, **event_args):
    pdf = anvil.server.call('ExportReport', 'TenantReport')
    anvil.media.download(pdf)
   
  def button_ArchivedTenants_click(self, **event_args):
    alert(content=frm_TenantArchivedReport(),dismissible=True,large=True)

  






 