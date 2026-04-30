from guerrero import Guerrero
from mago import Mago
from arquero import Arquero

# Crear héroes
heroes = [
    Guerrero("Thorin", 3),
    Mago("Gandalf", 5),
    Arquero("Legolas", 4)
]

# Crear enemigo
orco = Guerrero("Orco", 1)

# Contador de turnos
turno = 1

print("===== INICIO DE LA BATALLA =====")

# Bucle principal
while orco.esta_vivo():
    print(f"\n--- Turno {turno} ---")
    
    for heroe in heroes:
        # Si el orco sigue vivo, atacan
        if orco.esta_vivo():
            heroe.atacar(orco)

    turno += 1

print("\n===== BATALLA TERMINADA =====")
print(f"La batalla duró {turno - 1} turnos")

# Estado final
print("\nEstado final:")
for heroe in heroes:
    print(heroe)

print(orco)