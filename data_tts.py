import pandas as pd

# Carregar o CSV com os dados
df = pd.read_csv('meu_dataset.csv')

# Verificar se há valores ausentes
print(df.isnull().sum())  # Isso mostrará quantos valores ausentes existem por coluna

# Preencher valores ausentes com uma string vazia ou remover linhas com valores ausentes
df['text'] = df['text'].fillna('')

# Criar uma lista para armazenar os dados no formato correto
tts_data = []
for index, row in df.iterrows():
    # Garantir que o texto é uma string
    texto_limpo = str(row['text']).strip()  # Usar str() para garantir que o valor seja uma string
    # Gerar a linha no formato esperado: 'audio_path|texto'
    linha = f"{row['audio_path']}|{texto_limpo}"
    tts_data.append(linha)

# Salvar em um novo arquivo .txt
with open('data_tts.txt', 'w') as f:
    for line in tts_data:
        f.write(line + '\n')

print("Arquivo de dados preparado com sucesso!")
