import anvil.users
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from .frm_House import frm_House
from .frm_Tenant import frm_Tenant
from .frm_WaterBill import frm_WaterBill
from .frm_Payment import frm_Payment
from .frm_Vacate import frm_Vacate
from .frm_Reports import frm_Reports

home_form = None

def get_form():
  if home_form is None:
    raise Exception("You must set the home form first.")
  return home_form

#Load House Form
def go_house():
  form = get_form()
  form.load_component(frm_House())
  
#Load Tenant Form
def go_tenant():
  form = get_form()
  form.load_component(frm_Tenant())

#Load Water Bill  Form
def go_waterbill():
  form = get_form()
  form.load_component(frm_WaterBill())
  
#Load Payment Form
def go_payment():
  form = get_form()
  form.load_component(frm_Payment())
  
#Load Vacate Form
def go_vacate():
  form = get_form()
  form.load_component(frm_Vacate())

#Load Report Form
def go_reports():
  form = get_form()
  form.load_component(frm_Reports())
  


  
  

