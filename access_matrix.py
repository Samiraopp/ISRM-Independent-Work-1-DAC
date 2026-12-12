"""
access_matrix.py
Module 1: Access matrix generator for a discretionary (DAC) security policy.

Variant 5: 7 subjects (users) x 6 objects.

Each cell of the matrix is a 3-bit number (0..7):
    bit 0 (weight 1) - Delegate Rights
    bit 1 (weight 2) - Write Access
    bit 2 (weight 4) - Read Access
"""
import random

# ---- Variant 5 parameters ------------------------------------------------
USERS = ["Admin", "Aruzhan", "Dos", "Beka",
         "Ayana", "Magzhan", "Kyanysh"]          # 7 subjects
OBJECTS = ["File_1", "File_2", "File_3",
           "CD-RW", "Flash_drive", "Database"]              # 6 objects
ADMIN = "Admin"

# ---- Permission bits -----------------------------------------------------
DELEGATE = 1   # 001
WRITE = 2      # 010
READ = 4       # 100
FULL_ACCESS = 7
FULL_DENIAL = 0

# (name used in the interface, bit weight, n = bit position starting from 1)
RIGHTS = {
    "delegate": (DELEGATE, 1),
    "write": (WRITE, 2),
    "read": (READ, 3),
}


def has_right(cell_value, n):
    """
    Check whether the n-th bit (n = 1, 2, 3) of the cell value equals 1.
    Integer division by 2^(n-1); an odd quotient means the bit is set.
    """
    return (cell_value // 2 ** (n - 1)) % 2 == 1


def describe(cell_value):
    """Human-readable form of a cell value, e.g. 6 -> 'Read, Write'."""
    if cell_value == FULL_DENIAL:
        return "Deny"
    if cell_value == FULL_ACCESS:
        return "Full Access"
    parts = []
    if has_right(cell_value, 3):
        parts.append("Read")
    if has_right(cell_value, 2):
        parts.append("Write")
    if has_right(cell_value, 1):
        parts.append("Delegate Rights")
    return ", ".join(parts)


def generate_matrix(users=USERS, objects=OBJECTS, admin=ADMIN, seed=None):
    """
    Build the M x N access matrix (M subjects, N objects).
    The administrator gets Full Access (7) to every object;
    all other users get random permissions in the range 0..7.
    """
    rng = random.Random(seed)
    matrix = []
    for user in users:
        if user == admin:
            row = [FULL_ACCESS] * len(objects)
        else:
            row = [rng.randint(0, 7) for _ in objects]
        matrix.append(row)
    return matrix


def print_matrix(matrix, users=USERS, objects=OBJECTS):
    """Print the matrix as a table similar to Table 1 of the assignment."""
    cells = [[describe(v) for v in row] for row in matrix]
    w0 = max(len(u) for u in users + ["Subject / Object"]) + 2
    widths = [max(len(objects[j]), max(len(cells[i][j]) for i in range(len(users)))) + 2
              for j in range(len(objects))]
    line = "+" + "-" * w0 + "".join("+" + "-" * w for w in widths) + "+"
    print(line)
    print("|" + "Subject / Object".center(w0)
          + "".join("|" + o.center(w) for o, w in zip(objects, widths)) + "|")
    print(line)
    for i, u in enumerate(users):
        print("|" + (" " + u).ljust(w0)
              + "".join("|" + (" " + cells[i][j]).ljust(w) for j, w in enumerate(widths)) + "|")
    print(line)


if __name__ == "__main__":
    m = generate_matrix()
    print_matrix(m)
