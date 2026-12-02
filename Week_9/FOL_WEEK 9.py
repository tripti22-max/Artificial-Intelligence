
# WEEK 9 - FIRST ORDER LOGIC
# Resolution Method
# Problem: Prove that John likes Peanuts

# A literal is represented as:
# (predicate, arguments, negation)
# Negation: True means NOT, False means positive

def literal(predicate, arguments, negated=False):
    return (predicate, arguments, negated)


def display_literal(lit):
    predicate, arguments, negated = lit
    sign = "~" if negated else ""
    return sign + predicate + "(" + ", ".join(arguments) + ")"


def display_clause(clause):
    if not clause:
        return "{}"
    return " OR ".join(display_literal(x) for x in clause)


# Resolution rule: remove complementary literals
def resolve(clause1, clause2):
    for lit1 in clause1:
        for lit2 in clause2:

            if (lit1[0] == lit2[0] and
                lit1[1] == lit2[1] and
                lit1[2] != lit2[2]):

                new_clause = (
                    clause1 - {lit1}
                ) | (
                    clause2 - {lit2}
                )

                return new_clause

    return None


def main():

    print("=" * 50)
    print(" FIRST ORDER LOGIC - RESOLUTION")
    print("=" * 50)

    # Step 1: Knowledge Base in CNF
    # Relevant clauses from the given problem

    C1 = {
        literal("food", ("Peanuts",), True),
        literal("likes", ("John", "Peanuts"))
    }

    C2 = {
        literal("eats", ("Anil", "Peanuts"), True),
        literal("killed", ("Anil",)),
        literal("food", ("Peanuts",))
    }

    C3 = {
        literal("eats", ("Anil", "Peanuts"))
    }

    C4 = {
        literal("alive", ("Anil",), True),
        literal("killed", ("Anil",), True)
    }

    C5 = {
        literal("alive", ("Anil",))
    }

    # Step 2: Negate the goal
    # Goal: likes(John, Peanuts)
    # Negated goal: NOT likes(John, Peanuts)

    goal = {
        literal("likes", ("John", "Peanuts"), True)
    }

    print("\nStep 1: Initial Clauses")
    print("C1:", display_clause(C1))
    print("C2:", display_clause(C2))
    print("C3:", display_clause(C3))
    print("C4:", display_clause(C4))
    print("C5:", display_clause(C5))

    print("\nStep 2: Negated Goal")
    print(display_clause(goal))

    # Step 3: Resolution process

    print("\nStep 3: Applying Resolution")

    R1 = resolve(goal, C1)
    print("\nResolution 1:")
    print("Result:", display_clause(R1))

    R2 = resolve(R1, C2)
    print("\nResolution 2:")
    print("Result:", display_clause(R2))

    R3 = resolve(R2, C3)
    print("\nResolution 3:")
    print("Result:", display_clause(R3))

    R4 = resolve(R3, C4)
    print("\nResolution 4:")
    print("Result:", display_clause(R4))

    R5 = resolve(R4, C5)
    print("\nResolution 5:")
    print("Result:", display_clause(R5))

    # Step 4: Check for contradiction

    print("\n" + "=" * 50)

    if R5 == set():
        print("EMPTY CLAUSE FOUND: {}")
        print("CONTRADICTION FOUND!")
        print("Hence, John likes Peanuts is PROVED.")
    else:
        print("Proof could not be completed.")

    print("=" * 50)
    print("1WA24CS316 - TRIPTI KUMARI")


if __name__ == "__main__":
    main()
