# synthesize_with_latest_checkpoint.py
import glob
import os
import subprocess


def get_latest_checkpoint(output_dir):
    # Encontrar todos os arquivos de checkpoint em todas as subpastas de output
    checkpoint_files = glob.glob(os.path.join(output_dir, "run-*/checkpoint_*.pth"))

    if checkpoint_files:
        # Pegar o arquivo mais recente baseado na data de criação
        latest_checkpoint = max(checkpoint_files, key=os.path.getctime)
        return latest_checkpoint
    else:
        raise FileNotFoundError(f"Nenhum checkpoint encontrado no diretório: {output_dir}")


def main():
    # Diretório raiz onde todas as pastas de experimentos estão (output)
    output_dir = '/Users/iagosilva/PycharmProjects/tts_creator/output'

    # Encontrar o último checkpoint
    latest_checkpoint = get_latest_checkpoint(output_dir)
    print(f"Último checkpoint encontrado: {latest_checkpoint}")

    # Determinar a pasta do experimento a partir do caminho do checkpoint
    experiment_dir = os.path.dirname(latest_checkpoint)
    config_path = os.path.join(experiment_dir, "config.json")

    # Verificar se o config.json existe
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Arquivo config.json não encontrado em: {config_path}")

    # Texto a ser sintetizado
    text_to_synthesize = "Olá, estou testando meu modelo de voz!"
    output_audio_path = "./teste_audio.wav"

    # Comando para sintetizar com o último checkpoint
    synthesize_command = [
        "python", "-m", "TTS.bin.synthesize",
        "--text", text_to_synthesize,
        "--model_path", latest_checkpoint,
        "--config_path", config_path,
        "--out_path", output_audio_path
    ]

    print(f"Gerando áudio com o comando: {' '.join(synthesize_command)}")

    # Executar o comando de síntese
    subprocess.run(synthesize_command, check=True)
    print(f"Áudio gerado salvo em: {output_audio_path}")


if __name__ == "__main__":
    main()