import csv
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader


class AdditionalDataset(Dataset):
    def __init__(self, path: str):
        self.samples = []
        with open(path, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                a = float(row["a"])
                b = float(row["b"])
                result = float(row["result"])

                self.samples.append((torch.tensor([a, b]), torch.tensor([result])))

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, i):
        return self.samples[i]


class AdditionalModel(nn.Module):
    def __init__(self):
        super().__init__()
        # As trained pipelines (Sequential)
        # input [2] → Linear(2,8) → ReLU → Linear(8,1) → output [1]
        # 8 neurons = 8 tasks
        # (2, 8) -> combine from 2 inputs to 8 neurons
        # (8, 1) -> combine from 8 neurons to 1 output
        # ReLU: if x > 0: return x; otherwise: 0
        self.net = nn.Sequential(
            nn.Linear(2, 8),
            nn.ReLU(),
            nn.Linear(8, 1),
        )

    def forward(self, x):
        return self.net(x)


dataset = AdditionalDataset("dataset.csv")
loader = DataLoader(dataset, batch_size=5, shuffle=True)
model = AdditionalModel()
loss_fn = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

for epoch in range(1000):
    total_loss = 0
    for inputs, targets in loader:
        optimizer.zero_grad()
        predictions = model(inputs)
        loss = loss_fn(predictions, targets)
        loss.backward()
        optimizer.step()
        total_loss += loss.item()

    print(f"Epoch {epoch} Loss: {total_loss:.4f}")

# write only weight result to file not actual model structure
torch.save(model.state_dict(), "additional_model.pt")
