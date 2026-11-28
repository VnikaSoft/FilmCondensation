import numpy as np
import matplotlib.pyplot as txt

data = np.loadtxt('Alpha-X.txt')

Alpha = data[:, 0]
X = data[:, 1]

# ==========================================================
# ФИЛЬТРАЦИЯ ДАННЫХ (чтобы убрать сингулярность в начале)
# Оставляем только точки, где X больше 1e-5 и Alpha положительная
# ==========================================================
mask = (X > 0.00001) & (Alpha > 0)
X_clean = X[mask]
Alpha_clean = Alpha[mask]
# ==========================================================

# Строим график по очищенным данным (добавил цвет, чтобы было виднее)
txt.plot(X_clean, Alpha_clean, 'o', color='tab:blue', markersize=2, label='Alpha')

# txt.xlim(left=0.00005)  <-- Эту строку можно убрать, так как мы уже отфильтровали X
txt.xlabel('X, m')
txt.ylabel('Alpha, W/(m²·K)') # Немного поправил подпись оси Y
txt.legend(loc='best', markerscale=3)
txt.minorticks_on()
txt.grid(which='major', linestyle='-', linewidth=0.7, alpha=0.7) 
txt.grid(which='minor', linestyle=':', linewidth=0.4, alpha=0.4) 

# Сохраняем
txt.savefig('Alpha-X.png', dpi=300, bbox_inches='tight')
print('Alpha was saved.')