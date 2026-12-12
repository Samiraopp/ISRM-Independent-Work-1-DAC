# Independent Work 1: Discretionary Access Control (DAC) Model

**Course:** Information Security Risk Management and Compliance, Astana IT University
**Student:** Assubayeva Samira, group CS-2410
**Variant:** 5 (7 subjects, 6 objects)

## Files

- `access_matrix.py`: module 1, builds the subject-to-object access matrix. Admin gets Full Access to every object; other users get random permissions.
- `dac_session.py`: module 2, interactive DAC session (identification, permission summary, `read`, `write`, `grant`, `quit`).

## Permission encoding

Each matrix cell is a 3-bit number (0..7):

| Bit | Weight | Right |
|---|---|---|
| 0 | 1 | Delegate Rights |
| 1 | 2 | Write |
| 2 | 4 | Read |

A right is checked by integer division by 2^(n-1) and testing whether the quotient is odd (`has_right`).

## How to run

Requires Python 3, no extra packages.

```
python dac_session.py            # random matrix
python dac_session.py --seed 1   # reproducible matrix used in the report
```

Users: Admin, Aruzhan, Dos, Beka, Ayana, Magzhan, Kyanysh. Type `exit` at the `User:` prompt to stop the program.
