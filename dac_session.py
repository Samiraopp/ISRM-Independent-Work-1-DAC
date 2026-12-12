"""
dac_session.py
Module 2: Interactive session under the Discretionary Access Control (DAC) policy.

Run:   python dac_session.py            (random matrix)
       python dac_session.py --seed 5   (reproducible matrix)
"""
import sys
from access_matrix import (USERS, OBJECTS, ADMIN, RIGHTS, READ, WRITE, DELEGATE,
                           has_right, describe, generate_matrix, print_matrix)


def find_user(name):
    """Return the index of a user (case-insensitive) or None."""
    for i, u in enumerate(USERS):
        if u.lower() == name.strip().lower():
            return i
    return None


def ask_object(prompt):
    """Ask for an object number (1..N). Return its index or None if invalid."""
    answer = input(prompt).strip()
    if not answer.isdigit() or not (1 <= int(answer) <= len(OBJECTS)):
        print(f"Invalid object number. Enter a number from 1 to {len(OBJECTS)}.")
        return None
    return int(answer) - 1


def show_permissions(matrix, u):
    for j, obj in enumerate(OBJECTS):
        print(f"  {j + 1}. {obj}: {describe(matrix[u][j])}")


def do_access(matrix, u, right_name):
    """Handle the 'read' and 'write' commands."""
    j = ask_object("Which object is the operation performed on? ")
    if j is None:
        return
    _, n = RIGHTS[right_name]
    if has_right(matrix[u][j], n):
        print("Operation succeeded.")
    else:
        print("Operation denied. You do not have permission to perform this action.")


def do_grant(matrix, u):
    """Handle the 'grant' command (delegation of rights) and update the matrix."""
    j = ask_object("For which object is the right being granted? ")
    if j is None:
        return
    # The subject must hold the Delegate Rights permission on this object.
    if not has_right(matrix[u][j], RIGHTS["delegate"][1]):
        print("Operation denied. You do not have permission to delegate rights on this object.")
        return
    right = input("Which right is being granted? (read / write / delegate) ").strip().lower()
    if right not in RIGHTS:
        print("Unknown right. Use: read, write or delegate.")
        return
    bit, n = RIGHTS[right]
    # A subject can only delegate a right that he/she holds.
    if not has_right(matrix[u][j], n):
        print("Operation denied. You cannot delegate a right that you do not have.")
        return
    target = input("To which user is the right being granted? ")
    t = find_user(target)
    if t is None:
        print("Operation failed. Unknown user.")
        return
    if t == u:
        print("Operation failed. You already own this right.")
        return
    if has_right(matrix[t][j], n):
        print(f"No changes. {USERS[t]} already has this right.")
        return
    matrix[t][j] += bit          # set the corresponding bit in the target's cell
    print("Operation succeeded.")


def session(matrix, u):
    print("Identification succeeded. Welcome to the system.")
    print("Your permissions:")
    show_permissions(matrix, u)
    while True:
        try:
            cmd = input("Awaiting your commands> ").strip().lower()
        except EOFError:
            cmd = "quit"
        if cmd in ("read", "write"):
            do_access(matrix, u, cmd)
        elif cmd == "grant":
            do_grant(matrix, u)
        elif cmd == "quit":
            print(f"Session for user {USERS[u]} ended. Goodbye!")
            return
        elif cmd == "":
            continue
        else:
            print("Unknown command. Available commands: read, write, grant, quit.")


def main():
    seed = None
    if "--seed" in sys.argv:
        seed = int(sys.argv[sys.argv.index("--seed") + 1])
    matrix = generate_matrix(seed=seed)
    print("Access matrix (discretionary policy):")
    print_matrix(matrix)
    print()
    while True:
        try:
            name = input("User: ")
        except EOFError:
            break
        if name.strip().lower() in ("exit", "stop"):
            break
        u = find_user(name)
        if u is None:
            print("Identification failed. Unknown user.")
            continue
        session(matrix, u)
    print("Program finished.")


if __name__ == "__main__":
    main()
