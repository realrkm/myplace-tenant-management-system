from ._anvil_designer import frm_TenantArchivedReportTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class frm_TenantArchivedReport(frm_TenantArchivedReportTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    if anvil.server.call('select_archivedtenant') != None:
      self.repeating_panel_1.items = sorted(anvil.server.call('select_archivedtenant'),key=lambda k: k['House'])
    
    self.data_grid_1.role = 'wide'
    self.refresh_data_bindings()
    
    