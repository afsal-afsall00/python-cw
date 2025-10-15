header="""receipt"""
book1="\n\tbooktitle:{}-{}".format("Python Basics",450)
book2="\n\tbooktitle:{}-{}".format("Data Science Intro",600)

totalprice=450+600
total="\ntotalprice=rs{}".format(totalprice)

mess="\nthank"+"-"+"you"

receipt=header+book1+book2+total+mess
print(receipt.upper())