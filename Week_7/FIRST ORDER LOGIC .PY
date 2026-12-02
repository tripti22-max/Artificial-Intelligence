
# WEEK 7 - FIRST ORDER LOGIC
# Implementation of Unification

def is_variable(term):
    return isinstance(term, str) and term in ["x", "y", "z", "u", "v"]


def occurs_check(variable, term, substitution):
    term = apply_substitution(term, substitution)

    if variable == term:
        return True

    if isinstance(term, tuple):
        return any(
            occurs_check(variable, item, substitution)
            for item in term[1:]
        )

    return False


def apply_substitution(term, substitution):
    if isinstance(term, str):
        while term in substitution:
            term = substitution[term]
        return term

    if isinstance(term, tuple):
        return tuple(
            [term[0]] +
            [apply_substitution(item, substitution) for item in term[1:]]
        )

    return term


def unify(term1, term2, substitution=None):

    if substitution is None:
        substitution = {}

    term1 = apply_substitution(term1, substitution)
    term2 = apply_substitution(term2, substitution)

    # If both terms are identical
    if term1 == term2:
        return substitution

    # If first term is a variable
    if is_variable(term1):
        if occurs_check(term1, term2, substitution):
            return None

        substitution[term1] = term2
        return substitution

    # If second term is a variable
    if is_variable(term2):
        if occurs_check(term2, term1, substitution):
            return None

        substitution[term2] = term1
        return substitution

    # Both terms must have the same predicate/function
    if isinstance(term1, tuple) and isinstance(term2, tuple):

        if term1[0] != term2[0]:
            return None

        if len(term1) != len(term2):
            return None

        for a, b in zip(term1[1:], term2[1:]):
            substitution = unify(a, b, substitution)

            if substitution is None:
                return None

        return substitution

    # Different constants cannot be unified
    return None


# Display result
def display_result(expression1, expression2):

    print("\nExpression 1:", expression1)
    print("Expression 2:", expression2)

    result = unify(expression1, expression2)

    if result is None:
        print("Unification Failed!")
    else:
        print("Unification Successful!")
        print("Substitution:", result)

        print("Unified Expression 1:",
              apply_substitution(expression1, result))

        print("Unified Expression 2:",
              apply_substitution(expression2, result))


# MAIN PROGRAM
print("FIRST ORDER LOGIC - UNIFICATION")
print("--------------------------------")

# Example 1: Successful unification
print("\nCASE 1: Successful Unification")

expr1 = ("Eats", "x", "Apple")
expr2 = ("Eats", "Riya", "y")

display_result(expr1, expr2)


# Example 2: Failed unification
print("\nCASE 2: Failed Unification")

expr3 = ("Knows", "John", "x")
expr4 = ("Knows", "x", "Elizabeth")

display_result(expr3, expr4)


print("\n1WA24CS316 - TRIPTI KUMARI")
