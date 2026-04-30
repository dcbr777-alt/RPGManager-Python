from guerrero import Guerrero
from mago import Mago
from arquero import Arquero
from interfaces import Habilidoso, Sanador

# Crear héroes
heroes = [
    Guerrero("Thorin", 3),
    Mago("Gandalf", 5),
    Arquero("Legolas", 4)
]

# Crear enemigo
orco = Guerrero("Orco", 1)

# ===== FASE 1: EQUIPAR =====
print("===== FASE 1: EQUIPAMIENTO =====")
heroes[0].equipar_item("Espada Legendaria")   # Thorin
heroes[2].equipar_item("Arco Elfico")         # Legolas

# ===== FASE 2: BATALLA =====
turno = 1

print("\n===== INICIO DE LA BATALLA =====")

while orco.esta_vivo():
    print(f"\n--- Turno {turno} ---")

    for heroe in heroes:

        if not orco.esta_vivo():
            break

        # Turno 2: usar habilidad especial si puede
        if turno == 2 and isinstance(heroe, Habilidoso):
            heroe.usar_habilidad_especial(orco)

        # Ataque normal
        if orco.esta_vivo():
            heroe.atacar(orco)

    turno += 1

# ===== FASE 3: SANACIÓN =====
print("\n===== FASE 3: SANACIÓN =====")

for heroe in heroes:
    if isinstance(heroe, Sanador):

        # Buscar héroe con menos vida
        heroe_mas_debil = min(heroes, key=lambda h: h.puntosVida)

        heroe.sanar(heroe_mas_debil)

# ===== RESULTADOS =====
print("\n===== BATALLA TERMINADA =====")
print(f"La batalla duró {turno - 1} turnos")

print("\nEstado final:")
for heroe in heroes:
    print(heroe)

print(orco)