import numpy as np

print("=" * 70)
print("ANÁLISIS ESTADÍSTICO COMPLETO - EJEMPLO PRÁCTICO")
print("=" * 70)

# numpy 2.x
rng = np.random.default_rng()
samples = rng.normal(loc=0.0, scale=1.0, size=1000)
print(samples)

# Forma recomendada en 2025
rng = np.random.default_rng()
datos = rng.normal(loc=70, scale=10, size=80)
print(datos)

# uniformss
rng = np.random.default_rng()
datos = rng.uniform(loc=70, scale=10, size=80)
print(datos)