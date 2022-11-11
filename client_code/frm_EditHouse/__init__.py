from ._anvil_designer import frm_EditHouseTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.users
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q


class frm_EditHouse(frm_EditHouseTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    if anvil.server.call("select_house") != None:
      self.drop_down_houses.items = sorted([(x['HouseNo'], x) for x in anvil.server.call("select_house")])
      
      
  def drop_down_houses_change(self, **event_args):
    row = self.drop_down_houses.selected_value
    
    self.txt_HouseNo.text= row['HouseNo']
    self.txt_TokenNo.text = row['TokenNo']
    self.txt_WaterMeterNo.text = row['WaterMeterNo']
    self.txt_RentAmount.text = row['RentAmount']
    self.txt_RentDeposit.text = row['RentDeposit']
    self.txt_WaterPerM3.text = row['WaterPerM3']
    self.txt_WaterDeposit.text = row['WaterDeposit']
    self.txt_Garbage.text = row['Garbage']
    self.drop_down_OccupationStatus.selected_value = row['Vacant']
    
  def btn_Update_click(self, **event_args):
    houseNo = self.txt_HouseNo.text
    tokenNo = self.txt_TokenNo.text
    waterMeterNo = self.txt_WaterMeterNo.text
    rentAmount = self.txt_RentAmount.text
    rentDeposit = self.txt_RentDeposit.text
    waterPerM3 = self.txt_WaterPerM3.text
    waterDeposit = self.txt_WaterDeposit.text
    garbage = self.txt_Garbage.text
    vacant = self.drop_down_OccupationStatus.selected_value

    #Ensure all fields have data
    if houseNo == '' or houseNo.isspace():
      alert("Sorry, please enter house number",title="Blank Field Found")
      self.txt_HouseNo.focus()
    elif tokenNo is None:
      alert("Sorry, please enter token number",title="Blank Field Found")
      self.txt_TokenNo.focus()
    elif waterMeterNo is None:
      alert("Sorry, please enter water meter number",title="Blank Field Found")
      self.txt_WaterMeterNo.focus()
    elif rentAmount is None:
      alert("Sorry, please enter rent amount",title="Blank Field Found")
      self.txt_RentAmount.focus()
    elif rentDeposit is None:
      alert("Sorry, please enter rent deposit amount",title="Blank Field Found")
      self.txt_RentDeposit.focus()
    elif waterPerM3 is None:
      alert("Sorry, please enter water per m3 amount",title="Blank Field Found")
      self.txt_WaterPerM3.focus()
    elif waterDeposit is None:
      alert("Sorry, please enter water deposit amount",title="Blank Field Found")
      self.txt_WaterDeposit.focus()
    elif garbage is None:
      alert("Sorry, please enter garbage amount",title="Blank Field Found")
      self.txt_Garbage.focus()
    elif vacant == '' or vacant.isspace():
      alert("Sorry, please select occupation status",title="Blank Field Found")
      self.drop_down_OccupationStatus.focus()
  
    #Rent amount and rent deposit must be equal
    elif rentAmount != rentDeposit:
      alert("Rent amount and rent deposit should be equal")
      self.txt_RentAmount.focus()
    
    #Save entries
    elif houseNo and tokenNo and waterMeterNo and rentAmount and rentDeposit and waterPerM3 and waterDeposit and garbage and vacant:
      anvil.server.call('updateHouseDetails', self.drop_down_houses.selected_value, houseNo.upper(), tokenNo, waterMeterNo, rentAmount, rentDeposit, waterPerM3, waterDeposit, garbage, vacant)
      alert('House Details Updated Successfully')
      
      self.drop_down_houses.selected_value = None
      self.txt_HouseNo.text = None
      self.txt_TokenNo.text = None
      self.txt_WaterMeterNo.text = None
      self.txt_RentAmount.text = None
      self.txt_RentDeposit.text = None
      self.txt_WaterPerM3.text = None
      self.txt_WaterDeposit.text = None
      self.txt_Garbage.text = None
      self.drop_down_OccupationStatus.selected_value = None
      
      self.drop_down_OccupationStatus.enabled = False

      self.drop_down_houses.items = sorted([(x['HouseNo'], x) for x in anvil.server.call("select_house")])
     
  def btn_AddNewHouse_click(self, **event_args):
    get_open_form().btn_House_click()

  
      

