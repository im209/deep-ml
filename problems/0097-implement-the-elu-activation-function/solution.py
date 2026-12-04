def elu(x: float, alpha: float = 1.0) -> float:
    """
    Compute the ELU activation function.

    Args:
        x (float): Input value
        alpha (float): ELU parameter for negative values (default: 1.0)

    Returns:
        float: ELU activation value
    """
    val=0
    e=2.718
    # Your code here
    if x>0:
        val=x
    else:
        val= alpha * ((e**x)-1)

    return round(val,4)