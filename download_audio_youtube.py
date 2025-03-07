import yt_dlp
import subprocess
import os

"""
https://www.youtube.com/watch?v=Nkakax5f61s
https://www.youtube.com/watch?v=_-rz4a-87gU&t=25s
https://www.youtube.com/watch?v=p8Z83ntiGMs
https://www.youtube.com/watch?v=xa8W7JLPWgk
https://www.youtube.com/watch?v=Tn5D94AOq94
"""

# Configuração
video_url = "https://www.youtube.com/watch?v=Tn5D94AOq94"
output_folder = "audios_originais"
os.makedirs(output_folder, exist_ok=True)

# Nome do arquivo sem extensão
filename = os.path.join(output_folder, "audio_extraido")

# Baixar o áudio do YouTube no formato original (ex: M4A)
ydl_opts = {
    "format": "bestaudio/best",
    "outtmpl": f"{filename}.%(ext)s",
}

# Baixar o áudio
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([video_url])

# Encontrar o arquivo baixado
original_audio = None
for file in os.listdir(output_folder):
    if file.startswith("audio_extraido") and file.endswith((".m4a", ".webm", ".opus", ".mp3")):
        original_audio = os.path.join(output_folder, file)
        break

# Converter para WAV no formato correto
audio_name = os.path.join(output_folder, "audio_final")
command = f'ffmpeg -i "{original_audio}" -vn -acodec pcm_s16le -ar 16000 -ac 1 "{audio_name}5.wav"'
subprocess.call(command, shell=True)

print("Áudio extraído e convertido com sucesso!")
