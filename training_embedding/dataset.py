import os
import numpy as np
import torch
from torch.utils.data import Dataset


class XRDArrayDataset(Dataset):
    """Simple Dataset that loads X (spectra) and y (labels) from .npy files."""

    def __init__(self, x_path, y_path=None, transform=None):
        self.x = np.load(x_path)
        self.y = np.load(y_path) if y_path and os.path.exists(y_path) else None
        self.transform = transform

    def __len__(self):
        return len(self.x)

    def __getitem__(self, idx):
        xi = self.x[idx].astype('float32')
        if self.transform:
            xi = self.transform(xi)
        xi = torch.from_numpy(xi)
        if self.y is None:
            return xi
        yi = int(self.y[idx])
        return xi, yi
