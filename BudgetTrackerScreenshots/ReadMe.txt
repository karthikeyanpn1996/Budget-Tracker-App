IMG_01-Login_Page: Login page with Password parsing. Username and Password should match the credentials to Cloud DB. Else a warning is thrown and the application will not launch.

"Monthly Transactions View" Page:
  IMG_02-MTV_Dropdown_Inputs:  2 Dropdown bars to Input Month and Year. If one of them is not selected, a warning is thrown.
  IMG_03-MTV_Transcations: Transcations fetched from Database for selected month of the year. RED: Expense | GREEN: Income. 
    When the "Fetch" button is pressed, the Transactions Table and a "Remove Data" Button are also shown.
  IMG_04-MTV_Remove_Transactions: When "Remove Data" button is pressed, each entry in the Table will have a checkbox and a combination of "Confirm" and "Cancel" buttons are shown. 
    When the "Confirm" button is pressed, the selected transactions will be deleted. When "Cancel" button is pressed, the checkboxes, "Confirm" and "Cancel" buttons are again hidden.
  
"Budget Tracking View" Page:
  IMG_05-BTV_Dropdown_Inputs: 2 Dropdown bars to Input Month and Year. If one of them is not selected, a warning is thrown.
  IMG_06-BTV_Expense_Categories: Budget Categories are fetched from Database for selected month of the year. 
    RED: Actual expense has exceeded Planned Budget | GREEN: Actual expense has not exceeded Planned Budget. (Vice-Versa for Savings)

"Make an Entry" Page:
  IMG_07a-ME_Inputs: A Dropdown to select the type of Entry(Income/Expense). A Datebox to select Date of the entry. A textfield beside it to enter the sender/receiver.
    A textfield in 3rd row to enter the Subject and another textfield to enter the amount (Only numbers allowed). 
    If any of them are not filled and the "Add to Table" button is pressed, an error is shown.
  IMG_07b-ME_Placeholder_Income / IMG_07c-Expense: Based on which type of entry is selected, the Placeholder for Sender/Receiver textfield is populated
  IMG_07d-ME_Datebox: Showing the Datebox.
  IMG_08-ME_Sample_Inputs: Showing sample inputs. When the User presses "Add to Table" a table is populated and viewed with the Entry Details, along with a "Remove from Table" Button.
  IMG_09-ME_Entries_Table: Shows a table where user can keep adding multiple entries. RED: Expense | GREEN: Income. If all Transactions are correct, 
    Then the user can press the "Finalize" button to send it to the DB. This can be immediately viewed in the "Monthly Transactions View" Page and "Budget Tracking View" Page.
  IMG_10-ME_Misc_added_to_Subject: When the Entry Type is "Expense" and the Subject doesn't fall under one of the Budget Categories, a "Misc." word is added in front. 
    This is done to categorise it as "Miscellaneous Expense".
  IMG_11-Remove_Entries: When the "Remove from Table" button is pressed, then the "Finalize" Button is replaced by a "Confirm" and a "Cancel" button, along with checkboxes for all entries.
    When one or more of the Entries are selected and the "Confirm" button is pressed, then it will be deleted from the Table and will not be sent to the DB.
    When the "Cancel" button is pressed, then the checkboxes, the "Confirm" button and the "Cancel" button are hidden. The " Finalize" button is shown again.
