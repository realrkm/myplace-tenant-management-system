from ._anvil_designer import MainTemplate
from anvil import *
import anvil.users
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.js
from .. import ModNavigation

class Main(MainTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    anvil.js.call('replaceBanner')
    
        
    while anvil.users.get_user() is None:
     anvil.users.login_with_form()
    
    anvil.server.call_s('get_stats')
    ModNavigation.home_form = self
    
  def load_component(self, cmpt):
    self.column_panel_content.clear()
    self.column_panel_content.add_component(cmpt)
    # Now refresh the page
    self.refresh_data_bindings()

  def link_home_click(self, **event_args):
    open_form('Main')
    
  def btn_House_click(self, **event_args):
    ModNavigation.go_house()
    #Now hide sidebar after clicking link. 
    #Additional function in standard-page.html
    self.call_js('hideSidebarIfModal')  
    
  def btn_Tenant_click(self, **event_args):
    ModNavigation.go_tenant()
    #Now hide sidebar after clicking link. 
    #Additional function in standard-page.html
    self.call_js('hideSidebarIfModal') 

  def btn_Bills_click(self, **event_args):
    ModNavigation.go_waterbill()
    #Now hide sidebar after clicking link. 
    #Additional function in standard-page.html
    self.call_js('hideSidebarIfModal')
  
  def btn_Payment_click(self, **event_args):
    ModNavigation.go_payment()
    #Now hide sidebar after clicking link. 
    #Additional function in standard-page.html
    self.call_js('hideSidebarIfModal')
    
  def button_logout_click(self, **event_args):
    open_form('LogoutBackground')
    anvil.users.logout()
    self.__init__()
    open_form('Main')

  def btn_Vacate_click(self, **event_args):
    ModNavigation.go_vacate()
    #Now hide sidebar after clicking link. 
    #Additional function in standard-page.html
    self.call_js('hideSidebarIfModal')
    
  def btn_Reports_click(self, **event_args):
    ModNavigation.go_reports()
    #Now hide sidebar after clicking link. 
    #Additional function in standard-page.html
    self.call_js('hideSidebarIfModal')


  


  

  


  

