"""Muestra el porcentaje de aprobados de cada grupo."""

ANCHO = 49

grupo1, alumnos1, aprobados1 = "1.º DAW D", 30, 24
grupo2, alumnos2, aprobados2 = "1.º DAW V", 28, 19
grupo3, alumnos3, aprobados3 = "1.º ASIR", 31, 27
total_alumnos = alumnos1 + alumnos2 + alumnos3
total_aprobados = aprobados1 + aprobados2 + aprobados3

# Porcentajes con un decimal, coma decimal y espacio antes de %
pct1: float = aprobados1 / alumnos1 * 100
# print(type(pct1))
pct1 = f"{pct1:.1f} %".replace(".", ",")
# print(type(pct1))
pct2 = aprobados2 / alumnos2 * 100
pct2 = f"{pct2:.1f} %".replace(".", ",")
pct3 = aprobados3 / alumnos3 * 100
pct3 = f"{pct3:.1f} %".replace(".", ",")
pct_total = total_aprobados / total_alumnos * 100
pct_total = f"{pct_total:.1f} %".replace(".", ",")

print(f"{'Grupo':<12}{'Matriculados':>14}", end="")
print(f"{'Aprobados':>11}{'Porcentaje':>12}")
print("-" * ANCHO)
print(f"{grupo1:<12}{alumnos1:>14}{aprobados1:>11}{pct1:>12}")
print(f"{grupo2:<12}{alumnos2:>14}{aprobados2:>11}{pct2:>12}")
print(f"{grupo3:<12}{alumnos3:>14}{aprobados3:>11}{pct3:>12}")
print("-" * ANCHO)
print(f"{'Total':<12}{total_alumnos:>14}", end="")
print(f"{total_aprobados:>11}{pct_total:>12}")
