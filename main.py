from helper import *
# DO NOT UPDATE CODE ABOVE THIS LINE

#TODO: (Input) Assign data to the variables.
#TODO: (Process) Calculate the total amount.
#TODO: (Output) Display invoice with information on the sale. 
item=("Textbook")
inv=("Invoice")
name=("SUNY Orange Abstract Co.")
units=3
COST=float(get_cost())
TAX_RATE=float(get_tax_rate())
subtotal=units*COST
SUBTOTAL=round(subtotal,2)
total=SUBTOTAL*TAX_RATE
Total=round(total,2)
output=print(name)
output=print(inv)
output=print("\n"+"="*37)
output=print(f"{'Item'}    {'Quanity'}  {'Unit Price'}  {'Subtotal'}")
output=print('-'*37)
output=print(f"{item}    {units}       {COST}      {SUBTOTAL}")
output=print("\n"+"="*37)
output=print(f"{'Total Tax'}                       {TAX_RATE}")
output=print(f"{'Total'}                         {Total}")
output=print("\n")
output=print("Thank you for shopping with the SUNY Orange Abstract Co.") 
'''
Ready for the extra credit?

TAX_RATE = get_tax_rate(False)
print(x)
'''