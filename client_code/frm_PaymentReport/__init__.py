from ._anvil_designer import frm_PaymentReportTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class frm_PaymentReport(frm_PaymentReportTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    if anvil.server.call('select_paymentfullreport') != None:
      self.repeating_panel_1.items = sorted(anvil.server.call('select_paymentfullreport'),key=lambda k: k['PaymentDate'])
      amountduetotal = 0
      amountpaidtotal = 0
      for x in self.repeating_panel_1.items:
        amountduetotal += x['AmountDue']
        amountpaidtotal += x['AmountPaid']
      
      self.text_box_1.text = amountduetotal
      self.text_box_2.text = amountpaidtotal
      self.text_box_3.text = amountduetotal - amountpaidtotal
      
      
    if anvil.server.call("select_tenant") != None:
      self.drop_down_select_tenants.items = sorted([(x['TenantName'], x) for x in anvil.server.call("select_tenant")])
    
    self.data_grid_1.role = 'wide'
    self.refresh_data_bindings()

  def button_1_click(self, **event_args):
    tenant = self.drop_down_select_tenants.selected_value
    if tenant is not None:
      anvil.server.call_s('select_paymentindividualreport', tenant)
  
    pdf = anvil.server.call('ExportReport', 'PaymentReport')
    anvil.media.download(pdf)
  
  def drop_down_select_tenants_change(self, **event_args):
    self.text_box_1.text = None
    self.text_box_2.text = None
    self.text_box_3.text = None
    self.repeating_panel_1.items = None
    
    if self.drop_down_select_tenants.selected_value != None:
      self.repeating_panel_1.items = sorted(anvil.server.call('select_paymentindividualreport', self.drop_down_select_tenants.selected_value),key=lambda k: k['PaymentDate'])
      amountduetotal = 0
      amountpaidtotal = 0
      for x in self.repeating_panel_1.items:
        amountduetotal += x['AmountDue']
        amountpaidtotal += x['AmountPaid']
      
      self.text_box_1.text = amountduetotal
      self.text_box_2.text = amountpaidtotal
      self.text_box_3.text = amountduetotal - amountpaidtotal