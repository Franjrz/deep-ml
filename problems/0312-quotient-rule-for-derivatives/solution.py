import numpy as np

def derivative_value_in_x(coeffs: list, x:float) -> float:
    value = 0
    for i in range(len(coeffs) - 1):
        value += coeffs[i] * (len(coeffs) - 1 - i) * (x ** (len(coeffs) - 2 - i))
    return value

def value_in_x(coeffs: list, x:float) -> float:
    value = 0
    for i in range(len(coeffs)):
        value += coeffs[i] * (x ** (len(coeffs) - 1 - i))
    return value

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    g_value = value_in_x(g_coeffs, x)
    gd_value = derivative_value_in_x(g_coeffs, x)
    h_value = value_in_x(h_coeffs, x)
    hd_value = derivative_value_in_x(h_coeffs, x)
    return (gd_value*h_value-g_value*hd_value)/(h_value**2)