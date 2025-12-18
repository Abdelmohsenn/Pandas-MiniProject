from functools import reduce
def get_col_max(col: list):
    """
    Compute the maximum value of a numerical column.

    Args:
        col (list): A list of numerical values. `None` values are ignored.

    Returns:
        The maximum value in the column (numeric type).

    Raises:
        TypeError: If the column contains non-numerical values (strings).
        ValueError: If the column is empty or contains only None values.
    """
    filtered_col = [x for x in col if x is not None]

    if not filtered_col:
        raise ValueError("Cannot compute max: column is empty or contains only None values")

    try:
        return reduce(lambda a, b: a if a > b else b, filtered_col)
    except TypeError as e:
        raise TypeError(f"Cannot compute max: column contains non-numerical values. Error: {e}")


def get_col_min(col: list):
    """
    Compute the minimum value of a numerical column.

    Args:
        col (list): A list of numerical values. `None` values are ignored.

    Returns:
        The minimum value in the column (numeric type).

    Raises:
        TypeError: If the column contains non-numerical values (strings).
        ValueError: If the column is empty or contains only None values.
    """
    filtered_col = [x for x in col if x is not None]

    if not filtered_col:
        raise ValueError("Cannot compute min: column is empty or contains only None values")

    try:
        return reduce(lambda a, b: a if a < b else b, filtered_col)
    except TypeError as e:
        raise TypeError(f"Cannot compute min: column contains non-numerical values. Error: {e}")


def get_col_mean(col: list):
    """
    Compute the mean (average) value of a numerical column.

    Args:
        col (list): A list of numerical values. `None` values are ignored.

    Returns:
        The mean value of the column (float).

    Raises:
        TypeError: If the column contains non-numerical values (strings).
        ValueError: If the column is empty or contains only None values.
    """
    filtered_col = [x for x in col if x is not None]

    if not filtered_col:
        raise ValueError("Cannot compute mean: column is empty or contains only None values")

    try:
        Sum = 0
        for num in filtered_col:
            Sum += num
        mean = Sum / len(filtered_col)
        return mean
    except TypeError as e:
        raise TypeError(f"Cannot compute mean: column contains non-numerical values. Error: {e}")


def get_col_median(col: list):
    """
    Compute the median value of a numerical column.

    Args:
        col (list): A list of numerical values. `None` values are ignored.

    Returns:
        The median value of the column (numeric type).

    Raises:
        TypeError: If the column contains non-numerical values (strings).
        ValueError: If the column is empty or contains only None values.
    """
    values = [x for x in col if x is not None]

    if not values:
        raise ValueError("Cannot compute median: column is empty or contains only None values")

    try:
        sortedCol = sorted(values)
        lenn = len(sortedCol)
        median = 0
        if len(sortedCol) % 2 == 0:
            median = (sortedCol[lenn // 2 - 1] + sortedCol[lenn // 2]) / 2
        else:
            median = sortedCol[lenn // 2]
        return median
    except TypeError as e:
        raise TypeError(f"Cannot compute median: column contains non-numerical values. Error: {e}")


def get_col_mode(col: list):
    """
    Compute the mode (most frequent value) of a column.

    Args:
        col (list): A list of values. `None` values are ignored.

    Returns:
        The mode value of the column. If multiple values have the same
        frequency, the first encountered is returned.
    """
    fr = {}
    mode = None
    max_count = 0
    for val in col:
        if val == None:
            continue

        if val in fr:
            fr[val] += 1
        else:
            fr[val] = 1

        if fr[val] > max_count:
            max_count = fr[val]
            mode = val
    return mode


def get_stat(data: dict, dtypes: dict, function):
    """
    Apply a statistical function to all numerical columns in a dataset.

    Args:
        data (dict): Dictionary where keys are column names and values are lists of column values.
        dtypes (dict): Dictionary where keys are column names and values are data types ('int', 'float', 'string').
        function (function): A function to apply to each numerical column (e.g., get_col_max, get_col_mean).

    Returns:
        dict: A dictionary where keys are column names and values are the result
        of applying the function to that column. Only numerical columns are processed.
    """
    results = {}
    for col_name, col in data.items():
        if dtypes[col_name] == "int" or dtypes[col_name] == "float":
            results[col_name] = function(col)

    return results
