import glob
import torch
import os
from pathlib import Path
import json

def get_latest_valid_checkpoint():
    project_root = Path(__file__).parent
    output_dir = project_root / 'output'
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Procurando checkpoints em: {output_dir}")
    all_files = os.listdir(output_dir)
    print(f"Todos os arquivos na pasta: {all_files}")
    checkpoint_files = glob.glob(os.path.join(output_dir, "**", "*.pth"), recursive=True)
    print(f"Arquivos .pth encontrados: {checkpoint_files}")
    if not checkpoint_files:
        return None, None
    latest_checkpoint = max(checkpoint_files, key=os.path.getctime)
    checkpoint_data = torch.load(latest_checkpoint, map_location="cpu")
    return latest_checkpoint, checkpoint_data


def load_config_with_project_root(config_path):
    project_root = Path(__file__).parent
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    # Ajusta os caminhos relativos no config para caminhos absolutos baseados no project_root
    for dataset in config["datasets"]:
        dataset["path"] = str(project_root / dataset["path"])
        dataset["meta_file_train"] = str(project_root / dataset["meta_file_train"])
        dataset["meta_file_val"] = str(project_root / dataset["meta_file_val"])

    config["output_path"] = str(project_root / config["output_path"])
    return config

def get_config_path():
    project_root = Path(__file__).parent
    config_path = project_root / "config.json"

    if not config_path.exists():
        raise FileNotFoundError(f"Arquivo config.json não encontrado em: {config_path}")

    # Carrega o config com caminhos ajustados
    config = load_config_with_project_root(config_path)

    # Salva o config ajustado temporariamente
    temp_config_path = project_root / "config_temp.json"
    with open(temp_config_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4)
    print('config_path: ', temp_config_path)
    return temp_config_path