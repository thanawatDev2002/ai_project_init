"""Train a small PyTorch MLP for binary classification.

Usage (from ml/):
    python src/train_pytorch.py --epochs 50
"""
from __future__ import annotations

import argparse
from pathlib import Path

import torch
from sklearn.metrics import accuracy_score
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

from data import load_split


class MLP(nn.Module):
    def __init__(self, n_in: int, hidden: int = 64, dropout: float = 0.2) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(n_in, hidden),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(hidden, 1),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x).squeeze(-1)  # logits


def main() -> None:
    parser = argparse.ArgumentParser(description="Train PyTorch MLP")
    parser.add_argument("--epochs", type=int, default=50)
    parser.add_argument("--lr", type=float, default=1e-3)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--out", type=Path, default=Path("artifacts/torch_mlp.pt"))
    args = parser.parse_args()

    torch.manual_seed(42)
    split = load_split()

    # Normalize with training statistics only (avoid leakage).
    mean = split.X_train.mean(axis=0)
    std = split.X_train.std(axis=0) + 1e-8
    X_train = torch.tensor((split.X_train - mean) / std, dtype=torch.float32)
    y_train = torch.tensor(split.y_train, dtype=torch.float32)
    X_test = torch.tensor((split.X_test - mean) / std, dtype=torch.float32)

    loader = DataLoader(TensorDataset(X_train, y_train), batch_size=args.batch_size, shuffle=True)
    model = MLP(X_train.shape[1])
    optimizer = torch.optim.Adam(model.parameters(), lr=args.lr)
    loss_fn = nn.BCEWithLogitsLoss()

    for epoch in range(1, args.epochs + 1):
        model.train()
        running = 0.0
        for xb, yb in loader:
            optimizer.zero_grad()
            loss = loss_fn(model(xb), yb)
            loss.backward()
            optimizer.step()
            running += loss.item() * len(xb)
        if epoch % 10 == 0:
            print(f"epoch {epoch:>3} | train loss {running / len(loader.dataset):.4f}")

    model.eval()
    with torch.no_grad():
        preds = (torch.sigmoid(model(X_test)) >= 0.5).int().numpy()
    acc = accuracy_score(split.y_test, preds)
    print(f"test accuracy: {acc:.4f}")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    torch.save(
        {
            "state_dict": model.state_dict(),
            "mean": mean,
            "std": std,
            "n_features": X_train.shape[1],
            "test_accuracy": float(acc),
        },
        args.out,
    )
    print(f"saved model -> {args.out}")


if __name__ == "__main__":
    main()
