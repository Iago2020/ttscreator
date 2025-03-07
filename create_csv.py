import os
import glob
import csv
import whisper
from pydub import AudioSegment

# Configuração
input_folder = "audios_originais"  # Pasta com os 5 áudios de 15 min
output_folder = "dataset"  # Pasta onde os cortes serão salvos
csv_file = "meu_dataset.csv"  # Nome do arquivo CSV
segment_length = 10 * 1000  # 10 segundos em milissegundos
whisper_model = "small"  # Modelo do Whisper ("tiny", "base", "small", "medium", "large")
language = "pt"  # Idioma da transcrição

# Criar pasta de saída se não existir
os.makedirs(output_folder, exist_ok=True)

# Carregar modelo Whisper
model = whisper.load_model(whisper_model)

# Abrir CSV para escrita
with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["audio_path", "text"])  # Cabeçalho do CSV

    # Listar os arquivos de áudio na pasta
    audio_files = sorted(glob.glob(f"{input_folder}/*.wav"))[:5]  # Garantir apenas 5 áudios

    for audio_index, audio_path in enumerate(audio_files):
        audio = AudioSegment.from_wav(audio_path)
        total_duration = len(audio)  # Duração total do áudio (ms)

        # Cortar o áudio em segmentos de 10 segundos
        for i, start in enumerate(range(0, total_duration, segment_length)):
            end = min(start + segment_length, total_duration)
            segment = audio[start:end]

            # Nome do arquivo segmentado
            segment_filename = f"{output_folder}/audio_{audio_index+1:02d}_{i:03d}.wav"
            segment.export(segment_filename, format="wav")

            # Transcrição com Whisper
            result = model.transcribe(segment_filename, language=language)

            # Adicionar entrada no CSV
            writer.writerow([segment_filename, result["text"]])

print("✅ Todos os áudios foram divididos, transcritos e o CSV foi criado com sucesso!")
