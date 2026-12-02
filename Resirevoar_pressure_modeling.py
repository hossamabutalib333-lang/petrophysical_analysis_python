# Resirvoar pressure modeling script
gradiant_value=0.09
pressure_value=float(input("enter intial pressure")) #psi
while pressure_value<5000:
 print(f"Final pressure is {pressure_value * gradiant_value}psi")
 pressure_value+=1000
 gradiant_value+=0.1