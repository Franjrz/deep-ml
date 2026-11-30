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
    p_25 = float(np.percentile(data, 25))
    p_50 = float(np.percentile(data, 50))
    p_75 = float(np.percentile(data, 75))
    values, counts = np.unique(data, return_counts=True)
    final_dict = {"mean": float(np.mean(data)),
    "median":float( np.median(data)),
    "mode": int(values[np.argmax(counts)]),
    "variance": float(np.var(data)),
    "standard_deviation": float(np.std(data)),
    '25th_percentile': p_25,
    '50th_percentile': p_50,
    '75th_percentile': p_75,
    'interquartile_range': p_75 - p_25}

    return final_dict