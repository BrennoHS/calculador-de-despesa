import pandas as pd
import matplotlib.pyplot as plt

# Ler a planilha Excel
df = pd.read_excel('despesas.xlsx')

# Calcular o total de despesas por categoria
total = df["Valor"].sum()
por_categoria = df.groupby("Categoria")["Valor"].sum()

# Mostrar o total de despesas (resultado)
print("Relatório de Despesas")
print(f"Total de despesas: R$ {total:.2f}")
print("Despesas por categoria:")
print(por_categoria)

# Gráfico para visualização das despesas por categoria
por_categoria.plot(kind='pie', title='Despesas por Categoria', figsize=(6, 6), autopct='%1.1f%%')
plt.title('Despesas por Categoria')
plt.ylabel('')
plt.gcf().canvas.manager.set_window_title("Calculadora de Despesas")
plt.show()