def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    dict_samples = {}
    for i in samples:
        if i in dict_samples.keys():
            dict_samples[i] += 1
        else:
            dict_samples[i] = 1
    return [(a, b/len(samples)) for a, b in dict_samples.items()]