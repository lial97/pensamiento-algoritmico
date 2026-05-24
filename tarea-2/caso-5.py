"""
En  un  hospital  existen  tres  áreas:  Ginecología,  Pediatría,  Traumatología.  El 
presupuesto anual del hospital se reparte conforme a la sig. tabla:  
 
Área:                        % del presupuesto:  
Ginecología                         40%  
Traumatología                       30% 
Pediatría                           30% 
 
Obtener la cantidad de dinero que recibirá cada área, para cualquier monto 
presupuesta
"""

presupuesto = float(input("Ingrese el presupuesto anual del hospital: $"))

ginecologia   = presupuesto * 0.40
traumatologia = presupuesto * 0.30
pediatria     = presupuesto * 0.30

print(f"\nGinecología:    ${ginecologia:,.2f}")
print(f"Traumatología:  ${traumatologia:,.2f}")
print(f"Pediatría:      ${pediatria:,.2f}")