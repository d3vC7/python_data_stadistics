import numpy as np

print("=" * 70)
print("ANÁLISIS ESTADÍSTICO COMPLETO - EJEMPLO PRÁCTICO")
print("=" * 70)

# numpy 2.x
rng = np.random.default_rng()
samples = rng.normal(loc=0.0, scale=1.0, size=10)
print(samples)

# Forma recomendada en 2025
rng = np.random.default_rng()
datos = rng.normal(loc=70, scale=10, size=80)
print(datos)

# uniforme
rng = np.random.default_rng()
datos = rng.uniform(low=0, high=10, size=10)
print(datos)

print("exporencial== Útil para modelar tiempos de espera..")
rng = np.random.default_rng()
datos = rng.exponential(scale=20, size=10)
print(datos)

print("poisson== Para contar eventos en un intervalo de tiempo o espacio. ..")
rng = np.random.default_rng()
datos = rng.poisson(lam=20, size=10)
print(datos)

print("=" * 70)
print("2. Generación de Datos Básicos")
print("=" * 70)

print("randint== Para contar eventos en un intervalo de tiempo o espacio. ..")
rng = np.random.default_rng()
datos = rng.randintegersint(low=1, high=30, size=10)
print(datos)