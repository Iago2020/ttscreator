from diffusers import StableDiffusionPipeline

print('diffusers')
# pipe = StableDiffusionPipeline.from_pretrained("stabilityai/stable-diffusion-2-1")
pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5")
print('pipe')
pipe.to("mps")  # Otimiza para Mac M1/M2
print('mps')

prompt = "Uma cidade futurista com neons e carros voadores"
print('prompt: ', prompt)
image = pipe(prompt).images[0]
print('image')
image.show()


"""
brew install cmake protobuf rust python@3.10 git
pip install torch torchvision torchaudio
pip install diffusers transformers accelerate

pip freeze > requirements.txt
"""