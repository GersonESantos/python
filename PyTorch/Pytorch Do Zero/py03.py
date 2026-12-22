import torch
import numpy as np
# Escalar 
escalar = torch.tensor(10)
print(escalar)
print(escalar.ndim)
print(escalar.shape)
print(escalar.item())
# Vetor
vetor = torch.tensor([5, 10])
print(vetor)
print(vetor.ndim)
print(vetor.shape)
print(vetor[0].item())
e1 = torch.tensor(6)
e2 = torch.tensor(8)
vetor_2 = torch.tensor([e1,e2])
print(vetor_2)
# Comparamdo com numpy
array = np.array([6,8])
print(array[0], vetor_2[0])
# falta ums minutuos do video
#  Tensor
tensor = torch.tensor([
    [[1,2,3], [4,5,6]], 
    [[-1,5,3], [12,-10,6]]
    ])
print(tensor.ndim)
print(tensor.shape)
print(tensor[0, 1, 0])