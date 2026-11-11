import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    arr = np.asarray(arr)
    
    # Check for Frobenius norm requirement
    if norm_type == 'frobenius':
        if arr.ndim != 2:
            raise ValueError("Array must be 2D for Frobenius norm")
        return float(np.linalg.norm(arr, ord='fro'))
    
    # Entrywise norms (L1, L2, Linf) for 1D or 2D arrays
    if norm_type == 'l1':
        return float(np.sum(np.abs(arr)))
    
    elif norm_type == 'l2':
        return float(np.linalg.norm(arr))
    
    elif norm_type == 'linf':
        return float(np.max(np.abs(arr)))
    
    else:
        raise ValueError(f"Unknown norm type: {norm_type}")