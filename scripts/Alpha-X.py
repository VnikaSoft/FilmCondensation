import numpy as np
import matplotlib.pyplot as txt

data = np.loadtxt('Alpha-X_0.txt')


Alpha_0 = data[:, 0]
X = data[:, 1]
data = np.loadtxt('Alpha-X_980.txt')
Alpha_980 = data[:, 0]
data = np.loadtxt('Alpha-X_COS.txt')
Alpha_COS = data[:, 0]

# ==========================================================
# ФИЛЬТРАЦИЯ ДАННЫХ (чтобы убрать сингулярность в начале)
# Оставляем только точки, где X больше 1e-5 и Alpha положительная
# ==========================================================
# mask = (X > 0.00001) & (Alpha_0 > 0)
# X_clean = X[mask]
# Alpha_0_clean = Alpha_0[mask]
# mask = (X > 0.00001) & (Alpha_980 > 0)
# Alpha_980_clean = Alpha_980[mask]
# ==========================================================

# Строим график по очищенным данным (добавил цвет, чтобы было виднее)
txt.plot(X, Alpha_0, 'o', color='tab:red', markersize=2, label='Alpha_0')
txt.plot(X, Alpha_980, 'o', color='tab:blue', markersize=2, label='Alpha_980')
txt.plot(X, Alpha_COS, 'o', color='tab:green', markersize=2, label='Alpha_COS')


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