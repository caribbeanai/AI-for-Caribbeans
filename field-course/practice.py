"""Check the invented market orders. Author: Adrian Dunkley."""
CASES = tuple("ABCDEFGH")
NEEDED = {"A", "C", "F"}
FLAGGED = {"A", "D", "F"}


def check(cases, needed, flagged):
    """A case appears once. An undefined rate is returned as None."""
    items = set(cases)
    if not items or len(items) != len(cases):
        raise ValueError("Use distinct nonempty case IDs")
    if not needed <= items or not flagged <= items:
        raise ValueError("An ID is missing from the case register")
    correct_flags = len(needed & flagged)
    return {"missed": sorted(needed - flagged),
            "extra_calls": sorted(flagged - needed),
            "accuracy": 1 - len(needed ^ flagged) / len(items),
            "precision": correct_flags / len(flagged) if flagged else None,
            "recall": correct_flags / len(needed) if needed else None}


if __name__ == "__main__":
    for choice in (FLAGGED, set(CASES), set()):
        print(sorted(choice), check(CASES, NEEDED, choice))
    result = check(CASES, NEEDED, FLAGGED)
    assert result["missed"] == ["C"] and result["accuracy"] == 0.75
    assert check(CASES, NEEDED, set())["precision"] is None
    try:
        check(CASES, NEEDED, {"Z"})
    except ValueError:
        pass
    else:
        raise AssertionError("Unknown ID was accepted")
