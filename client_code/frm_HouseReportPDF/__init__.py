from ._anvil_designer import frm_HouseReportPDFTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime, timedelta
import anvil.tz

class frm_HouseReportPDF(frm_HouseReportPDFTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
     # Any code you write here will run when the form opens.
    if anvil.server.call("select_house") != None:
      self.repeating_panel_1.items = sorted(anvil.server.call("select_house"), key=lambda k: k['HouseNo'])

    self.refresh_data_bindings()
    self.label_2.text = (datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S")