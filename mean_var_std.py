import numpy as np

def calculate(list):
# check if the list contains 9 elements
    if len(list) != 9:
        raise ValueError('List must contain nine numbers.')
# turns the list into a 3x3 matrix
    arr = np.array(list).reshape(3, 3)

# calculate matrix stats:

# columns stats (0)
    mean_axis1 = arr.mean(axis=0).tolist()
    var_axis1 = arr.var(axis=0).tolist() 
    std_axis1 = arr.std(axis=0).tolist()
    max_axis1 = arr.max(axis=0).tolist()
    min_axis1 = arr.min(axis=0).tolist()
    sum_axis1 = arr.sum(axis=0).tolist()


# lines stats (1)
    mean_axis2 = arr.mean(axis=1).tolist()
    var_axis2 = arr.var(axis=1).tolist()
    std_axis2 = arr.std(axis=1).tolist()
    max_axis2 = arr.max(axis=1).tolist()
    min_axis2 = arr.min(axis=1).tolist()
    sum_axis2 = arr.sum(axis=1).tolist()

# total stats ()
    mean_flattened = arr.mean().item()
    var_flattened = arr.var().item()
    std_flattened = arr.std().item()
    max_flattened = arr.max().item()
    min_flattened = arr.min().item()
    sum_flattened = arr.sum().item()

# dictionary as requested
    calculations = {
    'mean': [mean_axis1, mean_axis2, mean_flattened],
    'variance': [var_axis1, var_axis2, var_flattened],
    'standard deviation': [std_axis1, std_axis2, std_flattened],
    'max': [max_axis1, max_axis2, max_flattened],
    'min': [min_axis1, min_axis2, min_flattened],
    'sum': [sum_axis1, sum_axis2, sum_flattened]
    }


    return calculations