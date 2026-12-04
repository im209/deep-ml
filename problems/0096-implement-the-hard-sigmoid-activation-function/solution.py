def hard_sigmoid(x: float) -> float:
    """
    Implements the Hard Sigmoid activation function.

    Args:
        x (float): Input value

    Returns:
        float: The Hard Sigmoid of the input
    """
    # Your code here
    b=0
    if x<=-2.5:
        b=0
    elif x<2.5 and x>-2.5:
        b=0.2*x +0.5
    else:
        b=1
    

    return b