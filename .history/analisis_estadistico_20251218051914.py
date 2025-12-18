import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("=" * 70)
print("ANÁLISIS ESTADÍSTICO COMPLETO - EJEMPLO PRÁCTICO")
print("=" * 70)

# ============================================================================
# 1. CREACIÓN DE DATOS - DOS GRUPOS PARA COMPARACIÓN
# ============================================================================

print("\n1. CREACIÓN DE DATOS DE EJEMPLO")
print("-" * 40)

# grupo a, istribución normal con algunos valores atípicos.
np.random.seed(42)