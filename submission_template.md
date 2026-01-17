# AI Code Review Assignment (Python)

## Candidate
- Name:DUSHIMIMANA Julienne
- Approximate time spent: ~75 minutes

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- The function divides by the total number of orders, even though cancelled orders are excluded from the sum.
- This produces an incorrect average when cancelled orders exist.
- Division by zero can occur if the input list is empty.

### Edge cases & risks
- Empty input list causes a division-by-zero error.
- All orders cancelled results in an incorrect average.
- Missing or malformed order entries (amount, status) can raise runtime errors.

### Code quality / design issues
- Assumes all elements are valid dictionaries with required keys.
- Lacks defensive checks for input validity.
- The denominator logic does not match the business intent.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only non-cancelled orders in the denominator.
- Safely handle empty input and zero valid orders.
- Added minimal type and key validation.
- Return a predictable numeric result (0.0) for invalid scenarios.

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- Orders list with a mix of cancelled and non-cancelled orders.
- All orders cancelled.
- Empty list.
- Orders with missing or invalid amount or status fields.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- Incorrectly claims cancelled orders are excluded from the denominator.
- Does not mention failure cases such as empty input or invalid data.
- Overstates correctness.

### Rewritten explanation
- This function calculates the average order value by summing the amounts of all non-cancelled orders and dividing by the number of valid, non-cancelled orders. It safely handles empty input, ignores malformed orders, and avoids division by zero by returning 0.0 when no valid orders are present.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original implementation produces incorrect results and contains unsafe assumptions. The denominator logic is fundamentally flawed—dividing by all orders instead of valid orders yields incorrect averages. Additionally, division by zero crashes on empty input. The corrected version safely handles edge cases, validates input data, and counts only non-cancelled orders in the denominator.
- Confidence & unknowns: High confidence after fixes; business rules around zero-result handling and whether invalid orders should raise errors vs. be silently ignored should be confirmed with stakeholders.
---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- Treats any string containing "@" as a valid email.
- Counts clearly invalid emails as valid.

### Edge cases & risks
- Non-string inputs may cause incorrect validation.
- Empty strings and malformed addresses are falsely accepted.

### Code quality / design issues
- No clear definition of “valid email.”
- Explanation significantly overstates correctness.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Introduced basic but realistic email validation using a regular expression.
- Ensured only string inputs are evaluated.
- Preserved safe behavior for empty input.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- Valid emails (user@example.com).
- Invalid formats (@, a@b, user@).
- Non-string inputs.
- Empty list.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- "@" presence alone does not define a valid email.
- Misleading claim of correctness and safety.

### Rewritten explanation
- This function counts email addresses that match a basic valid email format. It ignores non-string and malformed inputs and safely returns zero when the input list is empty.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original logic is fundamentally inadequate—checking only for "@" presence does not validate emails. Strings like "@", "test@", or "@test" would be counted as valid. The corrected version uses a basic regex pattern that enforces structure (local@domain.extension) and filters non-string inputs, providing meaningful validation.
- Confidence & unknowns: High confidence after correction; if RFC 5322 compliance is required, a more sophisticated validation library would be needed.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- Divides by the total number of values instead of valid measurements.
- Can raise exceptions when encountering non-numeric values.
- Division by zero when all values are invalid or list is empty.

### Edge cases & risks
- Mixed input types (str, None, invalid strings).
- All values invalid.
- Empty input list.

### Code quality / design issues
- Incorrect denominator logic.
- Unsafe type conversion without error handling.
- Explanation does not match actual behavior.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only successfully converted numeric values.
- Safely ignore None and non-convertible inputs.
- Prevent division by zero.
- Preserve minimal and defensive design.

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

- Numeric values only.
- Mixed valid and invalid inputs.
- All invalid inputs.
- Empty list.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- The original code does not safely handle mixed input types.
- Incorrect denominator logic invalidates the average.
- Overstates robustness.

### Rewritten explanation
- This function computes the average of valid numeric measurements by converting values to floats where possible and ignoring None or non-convertible inputs. It avoids division by zero and returns 0.0 when no valid measurements are available.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original implementation has a critical logic error—dividing by all values instead of valid values produces mathematically incorrect averages. Additionally, the code can raise uncaught exceptions on non-convertible inputs. The corrected version safely converts inputs with try-except, skips invalid data gracefully, and avoids division by zero.
- Confidence & unknowns: High confidence in the fix; stakeholders should clarify whether exceptions during conversion should fail silently (current approach) or be logged for debugging purposes.