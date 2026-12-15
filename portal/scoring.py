def rank_destinations(ratings, rules):
    """Classroom scoring only; never a real immigration eligibility decision."""
    keys = ("education", "experience", "language")
    if any(type(ratings.get(k)) is not int or not 0 <= ratings[k] <= 5 for k in keys):
        raise ValueError("Each reviewer rating must be an integer from 0 to 5.")
    if len(rules) < 3 or len({r["destination"] for r in rules}) != len(rules):
        raise ValueError("At least three distinct destinations are required.")
    result = []
    for rule in rules:
        weights = [rule[k + "_weight"] for k in keys]
        if any(type(w) is not int or not 0 <= w <= 100 for w in weights) or sum(weights) != 100:
            raise ValueError("Weights must be whole numbers adding up to 100.")
        score = round(sum(ratings[k] / 5 * rule[k + "_weight"] for k in keys), 1)
        result.append({"destination": rule["destination"], "pathway": rule["pathway"], "score": score})
    return sorted(result, key=lambda r: (-r["score"], r["destination"]))[:3]
