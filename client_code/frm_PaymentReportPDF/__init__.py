from ._anvil_designer import frm_PaymentReportPDFTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime, timedelta
import anvil.tz

class frm_PaymentReportPDF(frm_PaymentReportPDFTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    if anvil.server.call('fetchPaymentReport') != None:
      self.repeating_panel_1.items = sorted(anvil.server.call('fetchPaymentReport'),key=lambda k: k['PaymentDate'])
      amountduetotal = 0
      amountpaidtotal = 0
      for x in self.repeating_panel_1.items:
        amountduetotal += x['AmountDue']
        amountpaidtotal += x['AmountPaid']

      self.text_box_1.text = amountduetotal
      self.text_box_2.text = amountpaidtotal
      self.text_box_3.text = amountduetotal - amountpaidtotal
      
    
    self.refresh_data_bindings()
    self.label_2.text = (datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S")

 