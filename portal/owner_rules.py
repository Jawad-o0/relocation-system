"""Owner-side validation (Muhammad). Pure Python: no Flask or database imports.

Rules come from Relocation_Project_Starting_Base.md section 3:
each destination row holds whole-number weights 0-100 for education,
experience and language, and the three weights must add up to 100.
"""
import re

CRITERIA = ("education", "experience", "language")
MAX_WEIGHT = 100
REQUIRED_TOTAL = 100

_FIELD_RE = re.compile(r"^(education|experience|language)_weight_(.+)$")
_REFERENCE_RE = re.compile(r"^[A-Za-z0-9._-]{1,40}$")


def field_name(criterion, rule_id):
    """Form field name for one weight, e.g. education_weight_3."""
    return f"{criterion}_weight_{rule_id}"


def parse_weight(raw):
    """Return (value, error). Accepts only whole numbers 0-100."""
    text = (raw or "").strip()
    if text == "":
        return None, "Required."
    if re.fullmatch(r"-[0-9]+", text):
        return None, "Cannot be negative."
    if not re.fullmatch(r"[0-9]+", text):
        return None, "Enter a whole number from 0 to 100."
    if len(text) > 6 or int(text) > MAX_WEIGHT:
        return None, "Must be 100 or less."
    return int(text), None


def validate_weights(configured_ids, form):
    """Validate the whole scoring form.

    configured_ids: rule IDs read from the database (never from the browser).
    form: mapping of submitted form fields.
    Returns (clean, errors):
      clean  = {rule_id: {"education": int, "experience": int, "language": int}}
               (only meaningful when errors is empty)
      errors = {field_name or "row_<id>" or "form": message}
    """
    allowed = {str(i) for i in configured_ids}
    errors = {}

    # Reject any weight field that targets a destination we did not configure.
    for key in form.keys():
        match = _FIELD_RE.match(key)
        if match and match.group(2) not in allowed:
            errors["form"] = "Unknown destination in submitted form."

    clean = {}
    for rule_id in configured_ids:
        row = {}
        row_ok = True
        for criterion in CRITERIA:
            name = field_name(criterion, rule_id)
            value, error = parse_weight(form.get(name))
            if error:
                errors[name] = error
                row_ok = False
            else:
                row[criterion] = value
        if row_ok:
            total = sum(row.values())
            if total != REQUIRED_TOTAL:
                errors[f"row_{rule_id}"] = (
                    f"Weights add up to {total}; they must add up to {REQUIRED_TOTAL}."
                )
        clean[rule_id] = row
    return clean, errors


def validate_payment_reference(raw):
    """Return (reference, error). Demo reference such as DEMO-002."""
    text = (raw or "").strip()
    if text == "":
        return None, "Enter a payment reference."
    if not _REFERENCE_RE.match(text):
        return None, "Use 1-40 letters, digits, dot, underscore or hyphen."
    return text, None
