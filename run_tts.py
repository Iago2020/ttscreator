import subprocess
from pathlib import Path

from config_tts import get_latest_valid_checkpoint, get_config_path


def test_tts(
    text="Ola, este e um teste do modelo TTS.",
    out_path="teste.wav"
):
    latest_checkpoint, checkpoint_data = get_latest_valid_checkpoint()

    config_path = get_config_path()
    print('config_path: ', config_path)
    print('latest_checkpoint: ', latest_checkpoint)
    model_path =  latest_checkpoint
    project_root = Path(__file__).parent
    python_exe = project_root / ".venv" / "Scripts" / "python.exe"
    if not python_exe.exists():
        raise FileNotFoundError(f"Executável Python não encontrado em: {python_exe}")

    test_command = [
        str(python_exe),
        "-m", "TTS.bin.synthesize",
        "--text", text,
        "--model_path", str(model_path),
        "--config_path", str(config_path),
        "--out_path", str(out_path)
    ]

    print(f"Executando comando: {' '.join(test_command)}")
    try:
        result = subprocess.run(test_command, check=True, text=True, capture_output=True)
        print("Saída do comando:")
        print(result.stdout)
        print(f"Arquivo de áudio gerado em: {out_path}")
    except subprocess.CalledProcessError as e:
        print(f"Erro ao executar o comando: {e}")
        print(f"Saída de erro: {e.stderr}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    test_tts()


# python test_tts.py