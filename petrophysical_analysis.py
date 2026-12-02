# petrophysical analysis script
GR=float(input("what is the Gamma ray"))
if  0>GR or GR>100:
    print("invalid")
elif GR>45:
    print("shale")
elif GR<45:
        Resistivity=float(input("what is the Resistivity?"))
        if Resistivity<2.00:
                    print("Brine sand")
        elif Resistivity>2.00:
         porosity=float(input("what is the porosity?"))
         Density=float(input("what is the Density?"))
         if porosity<15 and Density<2.5:
             print("GAS SAND")
         elif porosity>15 and Density>2.5:
             print("oil sand")
else:
    print("out of scale")
