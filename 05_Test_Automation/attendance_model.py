"""Reference implementation of proposed R06, independent of any real application."""
def percentage(present, total):
    if type(present) is not int or type(total) is not int:
        raise ValueError("Counts must be integers")
    if total < 0 or present < 0 or present > total:
        raise ValueError("Require 0 <= present <= total")
    return None if total == 0 else present * 100 / total

def eligible(present, total):
    percentage(present, total)  # Validate counts before comparison.
    return total > 0 and present * 100 >= total * 75
