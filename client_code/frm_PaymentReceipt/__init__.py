from ._anvil_designer import frm_PaymentReceiptTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class frm_PaymentReceipt(frm_PaymentReceiptTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    for x in anvil.server.call('exportPaymentReceipt'):
      
      self.lbl_TenantName.text = x['Tenant']
      self.lbl_TenantName_copy.text = x['Tenant']
      
      self.lbl_ReceiptNo.text = x['ReceiptNo']
      self.lbl_ReceiptNo_copy.text = x['ReceiptNo']
      
      self.lbl_Date.text = x['PaymentDate']
      self.lbl_Date_copy.text = x['PaymentDate']
      
      self.lbl_Period.text = x['PaymentDate'].strftime("%B") + "  " +x['PaymentDate'].strftime("%Y")
      self.lbl_Period_copy.text =self.lbl_Period.text
      
      if x['BalanceBF'] is not None:
        self.lbl_BalBFAmountDue.text = abs(x['BalanceBF'])
        self.lbl_BalBFAmountDue_copy.text = abs(x['BalanceBF'])
      else:
        self.lbl_BalBFAmountDue.text = x['BalanceBF']
        self.lbl_BalBFAmountDue_copy.text = x['BalanceBF']
      
      if self.lbl_BalBFAmountDue.text is None or self.lbl_BalBFAmountDue.text ==0:
        self.data_row_panel_balBF.visible=False
        self.data_row_panel_balBF_copy.visible=False
      else:
        self.data_row_panel_balBF.visible = True
        self.data_row_panel_balBF_copy.visible=True
      
      self.lbl_RentDue.text = x['RentDue']
      self.lbl_RentDue_copy.text = x['RentDue']
      
      self.lbl_RentPaid.text = x['RentPaid']
      self.lbl_RentPaid_copy.text = x['RentPaid']
      
      self.lbl_RentBal.text = x['RentBal']
      self.lbl_RentBal_copy.text = x['RentBal']
      
      self.lbl_WaterDue.text = x['WaterDue']
      self.lbl_WaterDue_copy.text = x['WaterDue']
      
      self.lbl_WaterPaid.text = x['WaterPaid']
      self.lbl_WaterPaid_copy.text = x['WaterPaid']
      
      self.lbl_WaterBal.text = x['WaterBal']
      self.lbl_WaterBal_copy.text = x['WaterBal']
      
      if self.lbl_WaterDue.text is None or self.lbl_WaterDue.text == 0:
        self.data_row_panel_water.visible = False
        self.data_row_panel_water_copy.visible = False
      else:
        self.data_row_panel_water.visible = True
        self.data_row_panel_water_copy.visible = True
      
      self.lbl_GarbageDue.text = x['GarbageDue']
      self.lbl_GarbageDue_copy.text = x['GarbageDue']
      
      self.lbl_GarbagePaid.text = x['GarbagePaid']
      self.lbl_GarbagePaid_copy.text = x['GarbagePaid']
      
      self.lbl_GarbageBal.text = x['GarbageBal']
      self.lbl_GarbageBal_copy.text = x['GarbageBal']
      
      self.lbl_RentDepositDue.text = x['RentDeposit']
      self.lbl_RentDepositDue_copy.text = x['RentDeposit']
      
      self.lbl_RentDepositPaid.text = x['RentDepositPaid']
      self.lbl_RentDepositPaid_copy.text = x['RentDepositPaid']
      
      self.lbl_RentDepositBal.text = x['RentDepositBal']
      self.lbl_RentDepositBal_copy.text = x['RentDepositBal']
      
      if self.lbl_RentDepositDue.text is None or self.lbl_RentDepositDue.text ==0:
        self.data_row_panel_rentDeposit.visible = False
        self.data_row_panel_rentDeposit_copy.visible = False
      else:
        self.data_row_panel_rentDeposit.visible= True
        self.data_row_panel_rentDeposit_copy.visible= True
        
      self.lbl_WaterDepositDue.text = x['WaterDeposit']
      self.lbl_WaterDepositDue_copy.text = x['WaterDeposit']
      
      self.lbl_WaterDepositPaid.text = x['WaterDepositPaid']
      self.lbl_WaterDepositPaid_copy.text = x['WaterDepositPaid']
      
      self.lbl_WaterDepositBal.text = x['WaterDepositBal']
      self.lbl_WaterDepositBal_copy.text = x['WaterDepositBal']
      
      if self.lbl_WaterDepositDue.text is None or self.lbl_WaterDepositDue.text ==0:
        self.data_row_panel_waterDeposit.visible= False
        self.data_row_panel_waterDeposit_copy.visible= False
      else:
        self.data_row_panel_waterDeposit.visible = True
        self.data_row_panel_waterDeposit_copy.visible = True
      
      self.lbl_TenancyAgreementDue.text = x['TenancyAgreement']
      self.lbl_TenancyAgreementDue_copy.text = x['TenancyAgreement']
      
      self.lbl_TenancyAgreementPaid.text = x['TenancyAgreement']
      self.lbl_TenancyAgreementPaid_copy.text = x['TenancyAgreement']
      
      self.lbl_TenancyAgreementBal.text = 0
      self.lbl_TenancyAgreementBal_copy.text = 0
      
      if self.lbl_TenancyAgreementDue.text is None or self.lbl_TenancyAgreementDue.text ==0:
        self.data_row_panel_tenancyAgreement.visible= False
        self.data_row_panel_tenancyAgreement_copy.visible= False
      else:
        self.data_row_panel_tenancyAgreement.visible = True
        self.data_row_panel_tenancyAgreement_copy.visible = True
      
      self.lbl_RepairDue.text = x['Repairs']
      self.lbl_RepairDue_copy.text = x['Repairs']
      
      self.lbl_RepairPaid.text  = x['Repairs']
      self.lbl_RepairPaid_copy.text  = x['Repairs']
      
      self.lbl_RepairBal.text = 0
      self.lbl_RepairBal_copy.text = 0
      
      if self.lbl_RepairDue.text is None or self.lbl_RepairDue.text ==0:
        self.data_row_panel_repair.visible= False
        self.data_row_panel_repair_copy.visible= False
      else:
        self.data_row_panel_repair.visible = True
        self.data_row_panel_repair_copy.visible = True
      
      self.lbl_PenaltyDue.text = x['Penalty']
      self.lbl_PenaltyDue_copy.text = x['Penalty']
      
      self.lbl_PenaltyPaid.text = x['Penalty']
      self.lbl_PenaltyPaid_copy.text = x['Penalty']
      
      self.lbl_PenaltyBal.text = 0
      self.lbl_PenaltyBal_copy.text = 0
      
      if self.lbl_PenaltyDue.text is None or self.lbl_PenaltyDue.text ==0:
        self.data_row_panel_penalty.visible= False
        self.data_row_panel_penalty_copy.visible= False
      else:
        self.data_row_panel_penalty.visible = True
        self.data_row_panel_penalty_copy.visible = True
      
      #Get Total Due
      TotalDue = 0 
      
      if self.lbl_BalBFAmountDue.text is not None:
        TotalDue += int(self.lbl_BalBFAmountDue.text)
      if self.lbl_RentDue.text is not None:
        TotalDue += int(self.lbl_RentDue.text)
      if self.lbl_WaterDue.text is not None:
        TotalDue += int(self.lbl_WaterDue.text)
      if self.lbl_GarbageDue.text is not None:
        TotalDue += int(self.lbl_GarbageDue.text)
      if self.lbl_RentDepositDue.text is not None:
        TotalDue += int(self.lbl_RentDepositDue.text)
      if self.lbl_WaterDepositDue.text is not None:
        TotalDue += int(self.lbl_WaterDepositDue.text)
      if self.lbl_TenancyAgreementDue.text is not None:
        TotalDue += int(self.lbl_TenancyAgreementDue.text)
      if self.lbl_RepairDue.text is not None:
        TotalDue += int(self.lbl_RepairDue.text)
      if self.lbl_PenaltyDue.text is not None:
        TotalDue += int(self.lbl_PenaltyDue.text)
        
      #Get Total Paid
      TotalPaid = 0
            
      if self.lbl_RentPaid.text is not None:
        TotalPaid += int(self.lbl_RentPaid.text)
      if self.lbl_WaterPaid.text is not None:
        TotalPaid += int(self.lbl_WaterPaid.text)
      if self.lbl_GarbagePaid.text is not None:
        TotalPaid += int(self.lbl_GarbagePaid.text)
      if self.lbl_RentDepositPaid.text is not None:
        TotalPaid += int(self.lbl_RentDepositPaid.text)
      if self.lbl_WaterDepositPaid.text is not None:
        TotalPaid += int(self.lbl_WaterDepositPaid.text)
      if self.lbl_TenancyAgreementPaid.text is not None:
        TotalPaid += int(self.lbl_TenancyAgreementPaid.text)
      if self.lbl_RepairPaid.text is not None:
        TotalPaid += int(self.lbl_RepairPaid.text)
      if self.lbl_PenaltyPaid.text is not None:
        TotalPaid += int(self.lbl_PenaltyPaid.text)
        
      self.lbl_TotalDue.text = TotalDue
      self.lbl_TotalDue_copy.text = self.lbl_TotalDue.text
      
      self.lbl_TotalPaid.text = TotalPaid
      self.lbl_TotalPaid_copy.text = self.lbl_TotalPaid.text
      
      self.lbl_TotalBal.text = self.lbl_TotalPaid.text - self.lbl_TotalDue.text
      self.lbl_TotalBal_copy.text = self.lbl_TotalBal.text
      
      #Set the font size of items in order to well in a page
      #Default is font 10
      
      rowCounter = 0
      
      
      if self.data_row_panel_balBF.visible == True:
        rowCounter += 1
      
      if self.data_row_panel_rent.visible == True:
        rowCounter += 1
      
      if self.data_row_panel_water.visible == True:
        rowCounter += 1
      
      if self.data_row_panel_garbage.visible == True:
        rowCounter += 1
      
      if self.data_row_panel_rentDeposit.visible == True:
        rowCounter += 1
      
      if self.data_row_panel_waterDeposit.visible == True:
        rowCounter += 1
      
      if self.data_row_panel_tenancyAgreement.visible == True:
        rowCounter += 1
      
      if self.data_row_panel_repair.visible == True:
        rowCounter += 1
      
      if self.data_row_panel_penalty.visible == True:
        rowCounter += 1
      
      
      
      #Assign font sizes
      if rowCounter == 3: # Rows visible - Rent, Water, Garbage
        self.rich_text_1.font_size = 14
        self.rich_text_1_copy.font_size = 14
        
        self.label_Date.font_size = 14
        self.label_Date_copy.font_size = 14
        
        self.lbl_Date.font_size = 14
        self.lbl_Date_copy.font_size = 14
        
        self.label_receiptNo.font_size = 14
        self.label_receiptNo_copy.font_size = 14
        
        self.lbl_ReceiptNo.font_size = 14
        self.lbl_ReceiptNo_copy.font_size = 14
        
        self.label_Tenant.font_size = 14
        self.label_Tenant_copy.font_size = 14
        
        self.lbl_TenantName.font_size = 14
        self.lbl_TenantName_copy.font_size = 14
          
        self.label_Period.font_size = 14
        self.label_Period_copy.font_size = 14
        
        self.lbl_Period.font_size = 14
        self.lbl_Period_copy.font_size = 14
        
        self.data_row_panel_title.font_size = 14
        self.data_row_panel_title_copy.font_size = 14
        
        self.data_row_panel_balBF.font_size = 14
        self.data_row_panel_balBF_copy.font_size = 14
        
        self.data_row_panel_rent.font_size = 14 
        self.data_row_panel_rent_copy.font_size = 14 
        
        self.data_row_panel_water.font_size = 14
        self.data_row_panel_water_copy.font_size = 14
        
        self.data_row_panel_garbage.font_size = 14
        self.data_row_panel_garbage_copy.font_size = 14
        
        self.data_row_panel_rentDeposit.font_size = 14 
        self.data_row_panel_rentDeposit_copy.font_size = 14 
        
        self.data_row_panel_waterDeposit.font_size = 14
        self.data_row_panel_waterDeposit_copy.font_size = 14
        
        self.data_row_panel_tenancyAgreement.font_size = 14 
        self.data_row_panel_tenancyAgreement_copy.font_size = 14 
        
        self.data_row_panel_repair.font_size = 14
        self.data_row_panel_repair_copy.font_size = 14
        
        self.data_row_panel_penalty.font_size = 14
        self.data_row_panel_penalty_copy.font_size = 14
      
        self.data_row_panel_total.font_size = 14
        self.data_row_panel_total_copy.font_size = 14
        
      elif rowCounter == 4: 
        #self.spacer_1.height = 0
        #self.spacer_2.height = 0
        
        self.rich_text_1.font_size = 11
        self.rich_text_1_copy.font_size = 11
        
        self.label_Date.font_size = 11
        self.label_Date_copy.font_size = 11
        
        self.lbl_Date.font_size = 11
        self.lbl_Date_copy.font_size = 11
        
        self.label_receiptNo.font_size = 11
        self.label_receiptNo_copy.font_size = 11
        
        self.lbl_ReceiptNo.font_size = 11
        self.lbl_ReceiptNo_copy.font_size = 11
        
        self.label_Tenant.font_size = 11
        self.label_Tenant_copy.font_size = 11
        
        self.lbl_TenantName.font_size = 11
        self.lbl_TenantName_copy.font_size = 11
          
        self.label_Period.font_size = 11
        self.label_Period_copy.font_size = 11
        
        self.lbl_Period.font_size = 11
        self.lbl_Period_copy.font_size = 11
        
        self.data_row_panel_title.font_size = 11
        self.data_row_panel_title_copy.font_size = 11
        
        self.data_row_panel_balBF.font_size = 11
        self.data_row_panel_balBF_copy.font_size = 11
        
        self.data_row_panel_rent.font_size = 11 
        self.data_row_panel_rent_copy.font_size = 11 
        
        self.data_row_panel_water.font_size = 11
        self.data_row_panel_water_copy.font_size = 11
        
        self.data_row_panel_garbage.font_size = 11
        self.data_row_panel_garbage_copy.font_size = 11
        
        self.data_row_panel_rentDeposit.font_size = 11 
        self.data_row_panel_rentDeposit_copy.font_size = 11 
        
        self.data_row_panel_waterDeposit.font_size = 11
        self.data_row_panel_waterDeposit_copy.font_size = 11
        
        self.data_row_panel_tenancyAgreement.font_size = 11 
        self.data_row_panel_tenancyAgreement_copy.font_size = 11 
        
        self.data_row_panel_repair.font_size = 11
        self.data_row_panel_repair_copy.font_size = 11
        
        self.data_row_panel_penalty.font_size = 11
        self.data_row_panel_penalty_copy.font_size = 11
      
        self.data_row_panel_total.font_size = 11
        self.data_row_panel_total_copy.font_size = 11
        
      elif rowCounter == 5: 
        self.spacer_1.height = 0
        self.spacer_2.height = 0
        
        self.rich_text_1.font_size = 11
        self.rich_text_1_copy.font_size = 11
        
        self.label_Date.font_size = 11
        self.label_Date_copy.font_size = 11
        
        self.lbl_Date.font_size = 11
        self.lbl_Date_copy.font_size = 11
        
        self.label_receiptNo.font_size = 11
        self.label_receiptNo_copy.font_size = 11
        
        self.lbl_ReceiptNo.font_size = 11
        self.lbl_ReceiptNo_copy.font_size = 11
        
        self.label_Tenant.font_size = 11
        self.label_Tenant_copy.font_size = 11
        
        self.lbl_TenantName.font_size = 11
        self.lbl_TenantName_copy.font_size = 11
          
        self.label_Period.font_size = 11
        self.label_Period_copy.font_size = 11
        
        self.lbl_Period.font_size = 11
        self.lbl_Period_copy.font_size = 11
        
        self.data_row_panel_title.font_size = 11
        self.data_row_panel_title_copy.font_size = 11
        
        self.data_row_panel_balBF.font_size = 11
        self.data_row_panel_balBF_copy.font_size = 11
        
        self.data_row_panel_rent.font_size = 11 
        self.data_row_panel_rent_copy.font_size = 11 
        
        self.data_row_panel_water.font_size = 11
        self.data_row_panel_water_copy.font_size = 11
        
        self.data_row_panel_garbage.font_size = 11
        self.data_row_panel_garbage_copy.font_size = 11
        
        self.data_row_panel_rentDeposit.font_size = 11 
        self.data_row_panel_rentDeposit_copy.font_size = 11 
        
        self.data_row_panel_waterDeposit.font_size = 11
        self.data_row_panel_waterDeposit_copy.font_size = 11
        
        self.data_row_panel_tenancyAgreement.font_size = 11 
        self.data_row_panel_tenancyAgreement_copy.font_size = 11 
        
        self.data_row_panel_repair.font_size = 11
        self.data_row_panel_repair_copy.font_size = 11
        
        self.data_row_panel_penalty.font_size = 11
        self.data_row_panel_penalty_copy.font_size = 11
      
        self.data_row_panel_total.font_size = 11
        self.data_row_panel_total_copy.font_size = 11
        
        
        
        
        
        
    
    
    
    
    
      
      
      
