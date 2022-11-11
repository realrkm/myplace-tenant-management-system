from ._anvil_designer import frm_HouseTemplate
from anvil import *
import anvil.users
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from ..frm_EditHouse import frm_EditHouse


class frm_House(frm_HouseTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def btn_Save_click(self, **event_args):
    houseNo = self.txt_HouseNo.text
    tokenNo = self.txt_TokenNo.text
    waterMeterNo = self.txt_WaterMeterNo.text
    rentAmount = self.txt_RentAmount.text
    rentDeposit = self.txt_RentDeposit.text
    waterPerM3 = self.txt_WaterPerM3.text
    waterDeposit = self.txt_WaterDeposit.text
    garbage = self.txt_Garbage.text
  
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
    
    #Avoid duplicate entries
    elif houseNo.upper() == anvil.server.call_s('checkDuplicateHouseDetails', houseNo.upper()):
      alert(f'{houseNo} exists in the system. Please add another house number.')
      self.txt_HouseNo.text = None
      self.txt_HouseNo.focus()
    elif tokenNo == anvil.server.call_s('checkDuplicateTokenNo', tokenNo):
      alert(f'{tokenNo} exists in the system. Please add another token number.')
      self.txt_TokenNo.text = None
      self.txt_TokenNo.focus()
    elif waterMeterNo == anvil.server.call_s('checkDuplicateWaterMeterNo', waterMeterNo):
      alert(f'{waterMeterNo} exists in the system. Please add another water meter number.')
      self.txt_waterMeterNo.text = None
      self.txt_waterMeterNo.focus()
    
    #Rent amount and rent deposit must be equal
    elif rentAmount != rentDeposit:
      alert("Rent amount and rent deposit should be equal")
      self.txt_RentAmount.focus()
      
    #Save entries
    elif houseNo and tokenNo and waterMeterNo and rentAmount and rentDeposit and waterPerM3 and waterDeposit and garbage:
      anvil.server.call('addHouseDetails', houseNo.upper(), tokenNo, waterMeterNo, rentAmount, rentDeposit, waterPerM3, waterDeposit, garbage)
      alert('House Details Added Successfully')
      
      self.txt_HouseNo.text = None
      self.txt_TokenNo.text = None
      self.txt_WaterMeterNo.text = None
      self.txt_RentAmount.text = None
      self.txt_RentDeposit.text = None
      self.txt_WaterPerM3.text = None
      self.txt_WaterDeposit.text = None
      self.txt_Garbage.text = None
      
  def btn_Edit_click(self, **event_args):
    get_open_form().load_component(frm_EditHouse())

