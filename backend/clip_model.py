import torch
import clip
import numpy as np
from PIL import Image

device = "cuda" if torch.cuda.is_available() else "cpu"
model, preprocess = clip.load("ViT-B/32", device=device)


def encode_image(frame):
    image = Image.fromarray(frame)
    image = preprocess(image).unsqueeze(0).to(device)

    with torch.no_grad():
        embedding = model.encode_image(image)

    embedding = embedding.cpu().numpy()
    embedding = embedding / np.linalg.norm(embedding)  # normalize
    return embedding


def encode_text(text):
    tokens = clip.tokenize([text]).to(device)

    with torch.no_grad():
        embedding = model.encode_text(tokens)

    embedding = embedding.cpu().numpy()
    embedding = embedding / np.linalg.norm(embedding)  # normalize
    return embedding
