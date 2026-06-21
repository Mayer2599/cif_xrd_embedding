import argparse
import os
import time
import yaml
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader

from training_embedding.dataset import XRDArrayDataset
from training_embedding.model import SimpleEmbeddingNet


def parse_args():
    parser = argparse.ArgumentParser(description='Train XRD embedding model (minimal example)')
    parser.add_argument('--data-x', type=str, required=True, help='Path to X numpy file (spectra)')
    parser.add_argument('--data-y', type=str, default=None, help='Path to y numpy file (labels)')
    parser.add_argument('--config', type=str, default='training_embedding/config.yaml')
    parser.add_argument('--device', type=str, default='cuda' if torch.cuda.is_available() else 'cpu')
    return parser.parse_args()


def load_config(path):
    with open(path) as f:
        return yaml.safe_load(f)


def train_one_epoch(model, dl, optim, loss_fn, device):
    model.train()
    total_loss = 0.0
    for batch in dl:
        if isinstance(batch, list) or isinstance(batch, tuple):
            x, y = batch
            x = x.to(device)
        else:
            x = batch.to(device)
        optim.zero_grad()
        emb = model(x)
        # simple self-supervised-like proxy: minimize L2 magnitude (placeholder)
        loss = loss_fn(emb, torch.zeros_like(emb))
        loss.backward()
        optim.step()
        total_loss += loss.item()
    return total_loss / len(dl)


def main():
    args = parse_args()
    cfg = load_config(args.config)
    device = torch.device(args.device)

    if not os.path.exists(args.data_x):
        raise FileNotFoundError(f"X data not found: {args.data_x}")

    x = np.load(args.data_x)
    input_dim = x.shape[1] if x.ndim > 1 else 1

    ds = XRDArrayDataset(args.data_x, args.data_y)
    dl = DataLoader(ds, batch_size=cfg.get('batch_size', 32), shuffle=True)

    model = SimpleEmbeddingNet(input_dim, embedding_dim=cfg.get('embedding_dim', 128)).to(device)
    optim = torch.optim.Adam(model.parameters(), lr=cfg.get('learning_rate', 1e-3))
    loss_fn = nn.MSELoss()

    epochs = cfg.get('epochs', 10)
    for ep in range(1, epochs + 1):
        t0 = time.time()
        loss = train_one_epoch(model, dl, optim, loss_fn, device)
        print(f"Epoch {ep}/{epochs} - loss: {loss:.6f} - time: {time.time()-t0:.1f}s")

    save_path = cfg.get('save_path', 'models/xrd_embedding_new.pth')
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    torch.save(model.state_dict(), save_path)
    print('Model saved to', save_path)


if __name__ == '__main__':
    main()
