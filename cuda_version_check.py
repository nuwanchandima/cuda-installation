import torch

# Check the CUDA version PyTorch is using
print("PyTorch CUDA Version:", torch.version.cuda)

# Check the cuDNN version PyTorch is using
print("PyTorch cuDNN Version:", torch.backends.cudnn.version())