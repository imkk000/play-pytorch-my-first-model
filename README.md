# POC my first model with additional using pytorch

# Why?

I want to learn how to trained my own model.
I chosen to start with `additional` problem,
because it is simple math, no complexity, and direct result.
I am using claude ai to trained myself, so some code comes from AI,
and it can mistake. I am not ML Engineer, but I just want to understand how it work?

## Prerequisite

- venv
- pytorch

## Step

0. Run `python -m venv venv`. Create venv directory
    - Use `pip freeze > requirements.txt` to export library
    - Use `pip install -r requirements.txt` to import library
1. Load `venv` to set environment with `source venv/bin/activate.fish`
2. Install for CPU `pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cpu`
3. Generate dataset from `python generate_data.py`. Output file name `dataset.csv`
4. Start to train with `python train_model.py`
    - Read csv
    - Load dataset
    - Train model with Adam
5. Check result with `python check_result.py`
    - Use binary search to find middle value

## Keyword

- torch.nn: toolbox to build a model
- MSE: Mean Square Error
- Adam: Adaptive Moment Estimation
- Neurons: learn different pattern from input
    - Too few: simpler
    - Too many: over kill
- lr = Learning Rate
- Gradient descent (GD) [Detail](https://medium.com/mmp-li/gradient-descent-%E0%B8%84%E0%B8%B5%E0%B8%A2%E0%B9%8C%E0%B9%80%E0%B8%A7%E0%B8%B4%E0%B8%A3%E0%B9%8C%E0%B8%94%E0%B8%97%E0%B8%B5%E0%B9%88-data-science-%E0%B8%95%E0%B9%89%E0%B8%AD%E0%B8%87%E0%B8%A3%E0%B8%B9%E0%B9%89%E0%B8%88%E0%B8%B1%E0%B8%81-machine-learning-101-b5c78c1787a0)

## Cautions

- torch use `floating point` NOT `integer`
- torch has own native number format type no python type so use `tensor` to convert them
