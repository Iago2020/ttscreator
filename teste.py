import torch

from config_tts import get_latest_valid_checkpoint

latest_checkpoint, checkpoint_data = get_latest_valid_checkpoint()
checkpoint = torch.load(latest_checkpoint, map_location="cpu")
print("Epoch:", checkpoint.get("epoch"))
print("Step:", checkpoint.get("step"))