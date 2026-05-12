import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2*np.pi, 2*np.pi, 100)

#b)
y = np.cos(x)
plt.plot(x, y, marker='o', label='f(x) = cos(x)', color='red')
plt.title('Gráficos de Funções Trigonométricas')
plt.xlabel('Domínio da Função: Valores de x')
plt.ylabel('Imagem da Função: Valores de y')
plt.legend()
plt.grid()
plt.gca().set_facecolor('lightgray')
plt.show()

#c)
y = 2 * np.sin(3 * x)
plt.plot(x, y, marker='o', label='f(x) = 2.sen(3x)', color='green')
plt.title('Gráficos de Funções Trigonométricas')
plt.xlabel('Domínio da Função: Valores de x')
plt.ylabel('Imagem da Função: Valores de y')
plt.legend()
plt.grid()
plt.gca().set_facecolor('lightgray')
plt.show()

#d)
y = -4 * np.cos(5 * x) + 2
plt.plot(x, y, marker='o', label='f(x) = -4.cos(5x) + 2', color='yellow')
plt.title('Gráficos de Funções Trigonométricas')
plt.xlabel('Domínio da Função: Valores de x')
plt.ylabel('Imagem da Função: Valores de y')
plt.legend()
plt.grid()
plt.gca().set_facecolor('lightgray')
plt.show()

#e)
y= 3* np.sin(2 * x - np.pi) - 5
plt.plot(x, y, marker='o', label='f(x) = ', color='purple')
plt.title('Gráficos de Funções Trigonométricas')
plt.xlabel('Domínio da Função: Valores de x')
plt.ylabel('Imagem da Função: Valores de y')
plt.legend()
plt.grid()
plt.gca().set_facecolor('lightgray')
plt.show()


#a)

def S(t):
 return 50 + 20 * np.cos((np.pi * t)/6)
 t = np.arange(0, 13, 1)
 sinal = S(t)


 #c)
 plt.plot(t, volume, marker='o', color='red')
 plt.xlabel('Tempo (h)')
 plt.ylabel('Intensidade do Sinal (%)')
 plt.title('Oscilação do Sinal Wi-Fi')
 plt.grid()
 plt.gca().set_facecolor('lightgray')
 plt.show()