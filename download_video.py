import yt_dlp
import subprocess


def download_video(url, filename, resolution=1080):
    try:
        ydl_opts = {
            'format': f'bestvideo[height<={str(resolution)}][fps<=60]+bestaudio/best[height<={str(resolution)}][fps<=60]',  # Melhor vídeo até 720p60 + melhor áudio
            'outtmpl': filename,  # Caminho para salvar o vídeo
            'merge_output_format': 'mp4',  # Formato de saída após merge (se necessário)
            'postprocessors': [{
                'key': 'FFmpegVideoConvertor',
                'preferedformat': 'mp4'  # Converte para MP4 se não estiver nesse formato
            }],
            'geo_bypass_country': 'BR',  # Define o país para o Brasil
            'geo_bypass_language': 'pt'  # Define o idioma para português
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(url, download=True)
            titulo = info_dict.get('title', None)
            channel = info_dict.get('uploader', None)
            return titulo, channel
    except (Exception, ValueError) as e:
        print('error download_video: ', e)
        return None, None


def audio_limpo():
    command = f'ffmpeg -i {audio_name}.wav -af "highpass=f=200, lowpass=f=3000" {audio_name}_limpo.wav'
    subprocess.call(command, shell=True)


def extract_audio():
    command = f'ffmpeg -i {filename}.mp4 -vn -acodec pcm_s16le -ar 16000 -ac 1 {audio_name}.wav'
    subprocess.call(command, shell=True)


url = 'https://www.youtube.com/watch?v=jIyXaLDvv9g&list=PLLXWR4NrK0ynhZ0QBCLjEdtDetTKdjco7&index=2'
audio_name = 'audio_1'
filename = 'cid_1'
# download_video(url=url, filename=filename, resolution=360)
# extract_audio()
audio_limpo()
