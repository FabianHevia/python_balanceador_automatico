'''

Ajusta un portafolio para mantener proporciones específicas.

'''

# Código

# Creamos dos diccionarios con portafolio y objetivo
portafolio = {"acciones": 5000, "bonos": 3000, "oro": 2000}
objetivo = {"acciones": 0.5, "bonos": 0.3, "oro": 0.2}

# Se suman los valores del diccionario de portafolios
total = sum(portafolio.values())
# Se ajusta por cada portafolio, el total por el objetivo menos el portafolio
ajustes = {k: round(total * objetivo[k] - portafolio[k], 2)
           for k in portafolio}

print("Ajustes necesarios:", ajustes)