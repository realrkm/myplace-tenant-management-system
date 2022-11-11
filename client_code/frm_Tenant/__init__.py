from ._anvil_designer import frm_TenantTemplate
from anvil import *
import anvil.users
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import datetime
from ..frm_EditTenants import frm_EditTenants

class frm_Tenant(frm_TenantTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    if anvil.server.call("select_VacantHouses") != None:
      self.drop_down_HouseNo.items = sorted([(x['HouseNo'], x) for x in anvil.server.call("select_VacantHouses")])
        
      
  def date_assigned_change(self, **event_args):
    if self.date_assigned.date > datetime.date.today():
      alert("Future Dates Not Allowed", title="Future Date")
      self.date_assigned.focus()
      self.date_assigned.date = None
      

  def btn_Save_click(self, **event_args):
    TenantName = self.txt_Name.text
    IDPP = self.txt_IDPPNo.text
    Mobile = self.txt_Mobile.text
    Email = self.txt_Email.text
    Size = self.txt_FamilySize.text
    Kin = self.txt_KinName.text 
    Phone = self.txt_KinPhone.text 
    Relationship = self.txt_Relationship.text 
    WorkPlace = self.txt_Work.text
    Position = self.txt_Position.text 
    Address = self.txt_Address.text
    Code = self.txt_Code.text
    Town = self.txt_Town.text
    Tel = self.txt_WorkTel.text
    DateAssigned = self.date_assigned.date
    HouseNo = self.drop_down_HouseNo.selected_value
    
    #Ensure no blank fields exist
    if TenantName == '' or TenantName.isspace():
      alert("Sorry, please enter tenant's name to proceed.",title="Blank Field Found")
      self.txt_Name.focus()
    elif IDPP == '' or IDPP.isspace():
      alert("Sorry, please enter ID / PP to proceed",title="Blank Field Found")
      self.txt_IDPPNo.focus()
    elif Mobile == '' or Mobile.isspace():
      alert("Sorry, please enter mobile number to proceed.",title="Blank Field Found")
      self.txt_Mobile.focus()
    elif Size is None:
      alert("Sorry, please enter family size to proceed",title="Blank Field Found")
      self.txt_FamilySize.focus()
    elif Kin == '' or Kin.isspace():
      alert("Sorry, please enter kin's name to proceed",title="Blank Field Found")
      self.txt_KinName.focus()
    elif Phone == '' or Phone.isspace():
      alert("Sorry, please enter kin's phone number to proceed.",title="Blank Field Found")
      self.txt_KinPhone.focus()
    elif Relationship == '' or Relationship.isspace():
      alert("Sorry, please enter relationship to proceed",title="Blank Field Found")
      self.txt_Relationship.focus()
    elif WorkPlace == '' or WorkPlace.isspace():
      alert("Sorry, please enter place of work to proceed",title="Blank Field Found")
      self.txt_Work.focus()
    elif Position == '' or Position.isspace():
      alert("Sorry, please enter position to proceed",title="Blank Field Found")
      self.txt_Position.focus()
    elif Address == '' or Address.isspace():
      alert("Sorry, please enter address to proceed",title="Blank Field Found")
      self.txt_Address.focus()
    elif Code == '' or Code.isspace():
      alert("Sorry, please enter postal code to proceed",title="Blank Field Found")
      self.txt_Code.focus()
    elif Town == '' or Town.isspace():
      alert("Sorry, please enter town to proceed",title="Blank Field Found")
      self.txt_Town.focus()
    elif Tel == '' or Tel.isspace():
      alert("Sorry, please enter work telephone to proceed",title="Blank Field Found")
      self.txt_WorkTel.focus()
    elif DateAssigned is None:
      alert("Sorry, please enter date to proceed",title="Blank Field Found")
      self.date_assigned.focus()
    elif HouseNo is None:
      alert("Sorry, please select house number to proceed",title="Blank Field Found")
      self.drop_down_HouseNo.focus()
    
    #Check for duplicate tenant mobile number
    elif Mobile == anvil.server.call("check_DuplicateTenantMobile", Mobile):
      alert("Sorry, please enter a different mobile number", title="Identical Mobile Number Found")
      self.txt_Mobile.focus()
      self.txt_Mobile.text = None
      
    #Save entries
    elif TenantName and IDPP and Mobile and Size and Kin and Phone and Relationship and WorkPlace and Position and Address and Code and Town and Tel and DateAssigned and HouseNo:
      anvil.server.call('addTenantDetails', TenantName,IDPP,Mobile,Email,Size,Kin,Phone,Relationship,WorkPlace,Position,Address,Code,Town,Tel,DateAssigned, HouseNo)
      alert('Tenant Details Added Successfully')
            
      self.txt_Name.text = None
      self.txt_IDPPNo.text = None
      self.txt_Mobile.text = None
      self.txt_Email.text = None
      self.txt_FamilySize.text = None
      self.txt_KinName.text  = None
      self.txt_KinPhone.text  = None
      self.txt_Relationship.text  = None
      self.txt_Work.text  = None
      self.txt_Position.text  = None
      self.txt_Address.text  = None
      self.txt_Code.text = None
      self.txt_Town.text = None
      self.txt_WorkTel.text = None
      self.date_assigned.date = None
      self.drop_down_HouseNo.selected_value = None
      
      self.drop_down_HouseNo.items = sorted([(x['HouseNo'], x) for x in anvil.server.call("select_VacantHouses")])

  def btn_Edit_click(self, **event_args):
    get_open_form().load_component(frm_EditTenants())
    
  

