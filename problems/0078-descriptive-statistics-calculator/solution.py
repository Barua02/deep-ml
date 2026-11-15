import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    data = np.asarray(data)

    mean_val = float(np.mean(data))
    median_val = float(np.median(data))

    values, counts = np.unique(data, return_counts=True)
    mode_val = int(values[np.argmax(counts)])

    var_val = float(np.var(data))          # population variance (divide by N)
    std_val = float(np.sqrt(var_val))

    p25 = float(np.percentile(data, 25))
    p50 = float(np.percentile(data, 50))
    p75 = float(np.percentile(data, 75))
    iqr = p75 - p25

    return {
        'mean': mean_val,
        'median': median_val,
        'mode': mode_val,
        'variance': var_val,
        'standard_deviation': std_val,
        '25th_percentile': p25,
        '50th_percentile': p50,
        '75th_percentile': p75,
        'interquartile_range': iqr,
    }


