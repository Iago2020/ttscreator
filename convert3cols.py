# Script para converter data_tts.txt para o formato ljspeech com 3 colunas e caminhos corrigidos
input_file = "/Users/iagosilva/PycharmProjects/tts_creator/data_tts.txt"
output_file = "/Users/iagosilva/PycharmProjects/tts_creator/data_tts_converted.txt"

with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
    for line in infile:
        line = line.strip()
        # Ignora linhas inválidas (sem '|' ou com mais de um '|')
        if '|' not in line or line.count('|') != 1:
            continue
        # Divide em caminho e transcrição
        audio_path, text = line.split('|')
        # Extrai o ID do caminho (remove 'dataset/' e '.wav')
        audio_id = audio_path.replace('dataset/', '').replace('.wav', '')
        # Usa apenas o nome do arquivo como caminho (remove 'dataset/')
        audio_file = audio_path.split('/')[-1]  # Pega apenas o nome do arquivo (ex.: audio_01_000.wav)
        # Monta a linha no formato ID|TRANSCRIÇÃO|CAMINHO
        new_line = f"{audio_id}|{text}|{audio_file}\n"
        outfile.write(new_line)

print("Conversão concluída! Novo arquivo salvo como data_tts_converted.txt")