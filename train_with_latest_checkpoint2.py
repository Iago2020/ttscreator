
import subprocess

from pathlib import Path

from config_tts import get_latest_valid_checkpoint, get_config_path


def main():
    project_root = Path(__file__).parent

    latest_checkpoint, checkpoint_data = get_latest_valid_checkpoint()

    if latest_checkpoint:
        print(f"Último checkpoint válido encontrado: {latest_checkpoint}")
        print(f'Epoch: {checkpoint_data["epoch"]}, Step: {checkpoint_data["step"]}')
        print("Chaves do checkpoint:", checkpoint_data.keys())
    else:
        print("Nenhum checkpoint válido encontrado. Iniciando treinamento do zero.")

    config_path = get_config_path()
    if not config_path.exists():
        raise FileNotFoundError(f"Arquivo config.json não encontrado em: {config_path}")

    # Define o caminho do Python no ambiente virtual usando a raiz do projeto
    python_exe = project_root / ".venv" / "Scripts" / "python.exe"

    # Verifica se o executável do Python existe no ambiente virtual
    if not python_exe.exists():
        raise FileNotFoundError(f"Executável Python não encontrado em: {python_exe}")


    # Monta o comando de treinamento usando o Python do ambiente virtual
    train_command = [
        str(python_exe),  # Caminho dinâmico do Python no ambiente virtual
        "-m", "TTS.bin.train_tts",
        "--config_path", str(config_path)
    ]

    if latest_checkpoint:
        train_command.extend(["--restore_path", str(latest_checkpoint)])

    print(f"Iniciando treinamento com o comando: {' '.join(train_command)}")
    subprocess.run(train_command, check=True)

if __name__ == "__main__":
    main()