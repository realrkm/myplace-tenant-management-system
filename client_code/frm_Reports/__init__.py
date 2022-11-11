from ._anvil_designer import frm_ReportsTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..frm_HouseReport import frm_HouseReport
from ..frm_TenantReport import frm_TenantReport
from ..frm_WaterBillReport import frm_WaterBillReport
from ..frm_PaymentReport import frm_PaymentReport

class frm_Reports(frm_ReportsTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def link_1_click(self, **event_args):
    self.content_panel_content.clear()
    self.content_panel_content.add_component(frm_HouseReport())
    # Now refresh the page
    self.refresh_data_bindings()

  def link_2_click(self, **event_args):
    self.content_panel_content.clear()
    self.content_panel_content.add_component(frm_TenantReport())
    # Now refresh the page
    self.refresh_data_bindings()

  def link_3_click(self, **event_args):
    self.content_panel_content.clear()
    self.content_panel_content.add_component(frm_WaterBillReport())
    # Now refresh the page
    self.refresh_data_bindings()

  def link_4_click(self, **event_args):
    self.content_panel_content.clear()
    self.content_panel_content.add_component(frm_PaymentReport())
    # Now refresh the page
    self.refresh_data_bindings()


