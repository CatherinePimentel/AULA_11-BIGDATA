# nome do filme , genero e lançamento

import pandas as pd 

dados = {
    'nome': ['Os Incríveis', 'Doze é demais','Avatar'],
    'gênero':['Infantil','Comédia','Aventura'],
    'lançamento':[2006,2010,2012]

}

print(dados)
print(type(dados))

df_dados = pd.DataFrame(dados)
print(df_dados)

print('\nPrintando o nome:')
print(df_dados['nome'])
print('\nPrintando o gênero:')
print(df_dados['gênero'])
print('\nPrintando o lançamento:')
print(df_dados['lançamento'])

