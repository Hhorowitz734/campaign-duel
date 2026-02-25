"""
Helpful clamp util for electorate computations.
"""


def _clamp(x: float, lo: float, hi: float) -> float:
    """
    Clamp x between lo and hi.

    Parameters
    ----------
    x : float
        Value to be clamped.
    lo : float 
        Minimum value.
    hi : float
        Maximum value.

    Returns
    -------
    float
        x clamped between lo and hi.
    """
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x
