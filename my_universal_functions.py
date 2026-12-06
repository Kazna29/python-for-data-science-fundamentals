"""Helper functions used in firstprog.ipynb."""

myName = "my_universal_functions"


def checkIfNumeric(L):
    """Return True if every item in the list L is an int or a float."""
    for x in L:
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            return False
    return True


def addAllNumerics(*args):
    """Add up all the numeric (int/float) arguments and return the total."""
    total = 0
    for x in args:
        if isinstance(x, (int, float)) and not isinstance(x, bool):
            total += x
    return total
