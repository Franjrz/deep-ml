import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    not_same_shape = (v1.shape != v2.shape)
    empy_vectors = (v1.size == 0 or v2.size == 0)
    m_v1 = np.linalg.norm(v1)
    m_v2 = np.linalg.norm(v2)
    zero_vectors = (m_v1 == 0 or m_v2 == 0)
    if not_same_shape or empy_vectors or zero_vectors:
        raise ValueError
    return float(np.dot(v1,v2)/(m_v1*m_v2))
    