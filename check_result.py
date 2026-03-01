import torch
import torch.nn as nn
import random


class AdditionalModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(2, 8),
            nn.ReLU(),
            nn.Linear(8, 1),
        )

    def forward(self, x):
        return self.net(x)


def predict(model, a: float, b: float) -> float:
    model.eval()  # disable training mode

    with torch.no_grad():  # disable gradient descent
        x = torch.tensor([[a, b]])
        result = model(x)
        return result.item()


model = AdditionalModel()
model.load_state_dict(torch.load("additional_model.pt"))


def find_edge_result(max_range: int, max_number: int) -> int:
    count_mistake = 0

    for _ in range(max_range):
        a = random.randint(0, max_number)
        b = random.randint(0, max_number)
        result = predict(model, float(a), float(b))
        # use round for simple math, it is not the best practice
        result_int = int(round(result))
        count_mistake += a + b != result_int

    return count_mistake


max_range_steps = [1_000, 10_000, 100_000, 1_000_000]
low, high = 0, 10_000
while low < high:
    mid = low + (high - low) // 2
    pass_count = 0
    for max_range in max_range_steps:
        if find_edge_result(max_range, mid) != 0:
            break

        pass_count += 1
        print(f"pass max_range={max_range}, max_number={mid}")

    if pass_count == len(max_range_steps):
        low = mid + 1
    else:
        high = mid
