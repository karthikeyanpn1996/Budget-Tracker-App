Check the "BudgetTrackerScreenshots" Folder for References

1. "Monthly Transactions View": It has two drop-down bars. One for month and one for year. Once month and year are entered, press the "Fetch" Button. 
  You should be able to see the data and Balance at the end of that month. If it is the current month of the year, the balance shown in up-to-date.
  If any entry needs to be deleted from the Table, Press the "Remove Data" Button and select one or more entries. Then press the "Confirm" button. Else press the "Cancel" button.

2. "Budget Tracking Overview": It also has two drop-down bars. This page displays the splits of Budget month-wise. 
  The Planned budget values can be changed under budgetView.py -> BudgetTracker -> displayTable()

3. "Make Entry": Here is the main part. The page has 5 inputs to be made:
	3.i. Entry Type: Income/Expense. It is a dropdown. It should always be only these 2. Based on this, the placeholder in (3.iii.) Input box will be populated

	3.ii. Date: Use the calendar to select the date

	3.iii. Sender/Receiver: This is where you can enter the sender/receiver, based on the Entry Type. No restrictions for this field.

	3.iv. Subject: This is the crucial part for "Budget Tracking View" page. If you choose "Expense" as Entry Type, the Subject should be one of the following types:
		3.iv.a: House Expenses: Enter Subject as "House _____" (Ex.: House Rent)		
    3.iv.b: Groceries: Enter Subject as "Groceries" (Ex.: Groceries)
		3.iv.c: Motorcycle Expenses: Enter Subject as "Motorcycle _____" (Ex.: Motorcycle Chain Cleaner) or Enter Subject as "Petrol" (Ex.: Petrol)
		3.iv.d: Public Transport Expenses: Enter Subject as "Train Ticket" (Ex.: Train Ticket)
		3.iv.e: EatOut Expenses: Enter Subject as "Breakfast", "Lunch" or "Dinner" (Ex.: Lunch)
		3.iv.f: Regular Expenses: to be determined based on customisation
		3.iv.g: Savings: Enter Type as "Expense" and Subject as "Transfer _____" for adding Savings (Ex.: Transfer to Savings account) or 
      Enter Type as "Income" and Subject as "Back Transfer" for subtracting Savings (Ex.: Back Transfer)
		3.iv.h: Misc. Expenses: Any uncategorised Subjects will be added as Misc. Expenses with a "Misc." Prefix. You can add it yourself when you enter the Subject. (Ex.: Misc. T-shirt purchase).
		3.iv.i: Friends Expenses: Enter Type as "Expense" and Subject as "To _____" (Ex.: To Martin as Loan) or 
      Enter Type as "Income" and Subject as "From ____" (Ex.: From Martin as Repayment)

	3.v. Amount: Enter the amount as Decimal (Ex.: 4.30). If whole number just enter as it is. (Ex.: 4 for 4.00)
                                                                                              
	3.vi. Button "Add to Table": This button will push the entered data to a Preview Table, where you can edit any Changes. Be sure to follow the structure mentioned above.
                                                                                              
	3.vii. Preview Table: Check for correctness of the data here.

  3.viii. Button "Remove from Table": If any of the Entries in the table is wrong, then just press the "Remove from Table" Button. 
    Select one or more entries from the Table and press the "Confirm" button to delete them.
    Press the "Cancel" button to abort.
                                                                                              
	3.viii. Button "Finalize": This button will push the Data from Preview Table to the Database. The entries can be checked in Other pages immediately.
