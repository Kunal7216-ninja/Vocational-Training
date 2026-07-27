"""
VocTra V2
Efficiency Calculator Module
"""


def calc_efficiency(score, time):
    """
    Calculate score per minute.

    Parameters
    ----------
    score : float
        Student score.

    time : float
        Time taken (minutes).

    Returns
    -------
    str
        Formatted efficiency message.
    """

    try:
        score = float(score)
        time = float(time)

    except (TypeError, ValueError):
        return "Please enter valid numeric values."

    if time <= 0:
        return "Time must be greater than 0."

    efficiency = score / time

    if efficiency >= 2:
        performance = "Excellent"

    elif efficiency >= 1.5:
        performance = "Good"

    elif efficiency >= 1:
        performance = "Average"

    else:
        performance = "Needs Improvement"

    return (
        f"Efficiency: {efficiency:.2f} points/min\n"
        f"Performance: {performance}"
    )