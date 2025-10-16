import pandas as pd
import matplotlib.pyplot as plt

try:
    file_path = 'SIM2024.csv'
    df = pd.read_csv(
        file_path,
        sep=';',
        encoding='latin1',
        low_memory=False
    )

except FileNotFoundError:
    print("ERRO: O arquivo 'SIM2024.csv' não foi encontrado. Verifique o nome e o local do arquivo.")
    exit()

total_rows, total_cols = df.shape
print(f"Questão 1:")
print(f"(i) Quantidade de Registros (Linhas): {total_rows}")
print(f"(ii) Quantidade de Campos (Colunas): {total_cols}")

print("\nQuestão 2: ")
missing_percentage = (df.isnull().sum() / len(df)) * 100
missing_to_plot = missing_percentage[missing_percentage > 0].sort_values()

# chart
plt.figure(figsize=(10, 14))
missing_to_plot.plot(kind='barh', color='steelblue')
plt.title('Percentage of Missing Data per Column')
plt.xlabel('Percentage (%)')
plt.ylabel('Columns')
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('dados_faltantes.png')
print("Gráfico 'dados_faltantes.png' foi salvo.")



print("\nQuestão 3:")
campos_interesse = ['IDADE', 'OCUP', 'ACIDTRAB']
percentual = (df[campos_interesse].isnull().sum() / len(df)) * 100
print("\nPercentual de dados faltantes (Geral):")
print(f"- IDADE: {percentual['IDADE']:.2f}%")
print(f"- OCUP: {percentual['OCUP']:.2f}%")
print(f"- ACIDTRAB: {percentual['ACIDTRAB']:.2f}%")



df['IDADE_str'] = df['IDADE'].astype(str)
df['IDADE_ANOS'] = pd.to_numeric(df['IDADE_str'].str[1:], errors='coerce').where(df['IDADE_str'].str.startswith('4'))

menores_5_anos = df[df['IDADE_ANOS'] < 5]
if not menores_5_anos.empty:
    faltantes_ocup_menores_5 = (menores_5_anos['OCUP'].isnull().sum() / len(menores_5_anos)) * 100
    print(f"para menores de 5 anos, a taxa de ausência de 'OCUP' é de: {faltantes_ocup_menores_5:.2f}%")
else:
    print("sem registro")

# Grupo 2: População economicamente ativa (20 a 60 anos)
ativos = df[(df['IDADE_ANOS'] >= 20) & (df['IDADE_ANOS'] <= 60)]
if not ativos.empty:
    missing_ocup_ativos = (ativos['OCUP'].isnull().sum() / len(ativos)) * 100
    print(f"20-60 anos: {missing_ocup_ativos:.2f}%")
else:
    print("...")


causas_externas_prefixos = ['V', 'W', 'X', 'Y']
df['CAUSA_EXTERNA'] = df['CAUSABAS'].str[0].isin(causas_externas_prefixos)
# Jovens Adultos
jovens_adultos = df[(df['IDADE_ANOS'] >= 20) & (df['IDADE_ANOS'] <= 40)]
if not jovens_adultos.empty:
    perc_externa_jovens = jovens_adultos['CAUSA_EXTERNA'].mean() * 100
    print(f"(20-40 anos): {perc_externa_jovens:.2f}%")
else:
    print("zzz")
# Idosos
idosos = df[df['IDADE_ANOS'] >= 65]
if not idosos.empty:
    perc_externa_idosos = idosos['CAUSA_EXTERNA'].mean() * 100
    print(f"65+ anos:  {perc_externa_idosos:.2f}%")
else:
    print("---")


campos_para_imputar = ['SEXO', 'RACACOR', 'ESC', 'PESO']
print(df[campos_para_imputar].isnull().sum())

df_imputado = df.copy()
for col in ['SEXO', 'RACACOR', 'ESC']:
    if not df_imputado[col].mode().empty:
        mode_val = df_imputado[col].mode()[0]
        df_imputado[col].fillna(mode_val, inplace=True)

median_val = df_imputado['PESO'].median()
df_imputado['PESO'].fillna(median_val, inplace=True)
print(df_imputado[campos_para_imputar].isnull().sum())

df_peso_completo = df[df['PESO'].notnull() & df['IDADEMAE'].notnull()]
df_peso_faltante = df[df['PESO'].isnull() & df['IDADEMAE'].notnull()]
if not df_peso_completo.empty and not df_peso_faltante.empty:
    print(df_peso_completo['IDADEMAE'].describe())
    print(df_peso_faltante['IDADEMAE'].describe())
else:
    print("")

plt.show()