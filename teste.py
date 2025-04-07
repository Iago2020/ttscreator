import subprocess

# Comando ffmpeg para converter e cortar os primeiros 5 minutos
input_file = "/Users/iagosilva/PycharmProjects/tts_creator/audios_originais/audio_final1.wav"
output_file = "audio_16khz_5min.wav"
command = [
    "ffmpeg",
    "-i", input_file,         # Arquivo de entrada
    "-ar", "16000",          # Taxa de amostragem para 16kHz
    "-ac", "1",              # Canal mono
    "-t", "300",             # Duração de 300 segundos (5 minutos)
    "-y",                    # Sobrescreve o arquivo de saída se já existir
    output_file              # Arquivo de saída
]

# Executa o comando
try:
    subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(f"Arquivo {output_file} gerado com sucesso!")
except subprocess.CalledProcessError as e:
    print(f"Erro ao processar o áudio: {e.stderr.decode()}")