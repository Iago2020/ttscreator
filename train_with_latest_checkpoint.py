# train_with_latest_checkpoint.py
import torch
import glob
import os
import subprocess


def get_latest_valid_checkpoint(output_dir):
    checkpoint_files = glob.glob(os.path.join(output_dir, "run-*/checkpoint_*.pth"))
    if not checkpoint_files:
        raise FileNotFoundError(f"Nenhum checkpoint encontrado no diretório: {output_dir}")
    checkpoint_files = sorted(checkpoint_files, key=os.path.getctime, reverse=True)
    for checkpoint_path in checkpoint_files:
        try:
            print(f"Tentando carregar: {checkpoint_path}")
            checkpoint = torch.load(checkpoint_path, map_location='cpu')
            print(f"Checkpoint válido encontrado: {checkpoint_path}")
            return checkpoint_path, checkpoint
        except (RuntimeError, EOFError) as e:
            print(f"Erro ao carregar {checkpoint_path}: {str(e)}. Tentando o próximo...")
    raise FileNotFoundError("Nenhum checkpoint válido encontrado no diretório: {output_dir}")


def main():
    output_dir = '/Users/iagosilva/PycharmProjects/tts_creator/output'
    latest_checkpoint, checkpoint_data = get_latest_valid_checkpoint(output_dir)
    print(f"Último checkpoint válido encontrado: {latest_checkpoint}")
    print(f'Epoch: {checkpoint_data["epoch"]}, Step: {checkpoint_data["step"]}')
    print("Chaves do checkpoint:", checkpoint_data.keys())
    experiment_dir = os.path.dirname(latest_checkpoint)
    config_path = os.path.join(experiment_dir, "config.json")
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Arquivo config.json não encontrado em: {config_path}")
    train_command = [
        "python", "-m", "TTS.bin.train_tts",
        "--config_path", config_path,
        "--restore_path", latest_checkpoint
    ]
    print(f"Iniciando treinamento com o comando: {' '.join(train_command)}")
    subprocess.run(train_command, check=True)

if __name__ == "__main__":
    main()