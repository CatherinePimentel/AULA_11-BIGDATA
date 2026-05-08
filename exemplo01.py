# pip install pandas - comando para baixar uma biblioteca no phuton
# p/ desinstalar : pip uninstall pandas
import pandas as pd 

dados = {
    'cargos': ['assistente', 'auxiliar', 'gerente'],
    'salários': [2500,1800,7500]
}

#'pyton'.capitalize()

print(dados)
print(type(dados))

# Usando o pandas 
df_dados = pd.DataFrame(dados)
df_dados = pd.DataFrame(dados)
print(df_dados)

print('\nPrintando os Cargos:')
print(df_dados['cargos'])
print('\nPrintando os Salários:')
print(df_dados['salários'])

