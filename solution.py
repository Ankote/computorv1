import sys

EPS = 1e-6


# ------------------ Utils ------------------

def clean(x):
    return int(x) if abs(x - int(x)) < EPS else x


def get_degree(a, b, c):
    if abs(a) > EPS:
        return 2
    elif abs(b) > EPS:
        return 1
    else:
        return 0


def is_int(x):
    return abs(x - int(x)) < EPS


def my_sqrt(x):
    if x < 0:
        return None
    if x == 0:
        return 0
    guess = x
    for _ in range(20):
        guess = (guess + x / guess) / 2
    return guess


def gcd(a, b):
    a, b = int(a), int(b)
    while b != 0:
        a, b = b, a % b
    return abs(a)


# ------------------ Parsing ------------------

def parse_terms(terms):
    coeffs = {}
    max_degree = 0

    for n in terms:
        if not n:
            continue

        # detect power
        if "X^" in n:
            coeff, power = n.split("X^")
            power = int(power)
        elif "X" in n:
            coeff = n.replace("X", "")
            power = 1
        else:
            coeff = n
            power = 0

        # normalize coeff
        if coeff in ["", "+"]:
            coeff = 1
        elif coeff == "-":
            coeff = -1
        else:
            coeff = float(coeff.replace("*", ""))

        coeffs[power] = coeffs.get(power, 0) + coeff
        max_degree = max(max_degree, power)

    return coeffs, max_degree


# ------------------ Printing ------------------

def print_reduced_form(coeffs):
    if not coeffs:
        print("Reduced form: 0 * X^0 = 0")
        return

    terms = []

    for power in sorted(coeffs.keys()):
        coeff = coeffs[power]
        if abs(coeff) < EPS:
            continue
        terms.append(f"{clean(coeff)} * X^{power}")

    if not terms:
        terms.append("0 * X^0")

    eq = " + ".join(terms).replace("+ -", "- ")
    print(f"Reduced form: {eq} = 0")


# ------------------ Solving ------------------

def solve_complex(a, b, delta):
    den = 2 * a
    real_num = -b
    sqrt_val = my_sqrt(-delta)

    print("Discriminant is strictly negative, the two complex solutions are:")

    if is_int(sqrt_val):
        real_num = int(real_num)
        den = int(den)
        imag_num = int(sqrt_val)

        g1 = gcd(real_num, den)
        r_num, r_den = real_num // g1, den // g1

        g2 = gcd(imag_num, den)
        i_num, i_den = imag_num // g2, den // g2

        if r_den < 0:
            r_den *= -1
            r_num *= -1
        if i_den < 0:
            i_den *= -1
            i_num *= -1

        print(f"{r_num}/{r_den} - {i_num}i/{i_den}")
        print(f"{r_num}/{r_den} + {i_num}i/{i_den}")
    else:
        real = real_num / den
        imag = sqrt_val / den
        print(f"{real:.6f} - {imag:.6f}i")
        print(f"{real:.6f} + {imag:.6f}i")


def solve_polynomial(coeffs, max_degree):
    print_reduced_form(coeffs)
    print(f"Polynomial degree: {max_degree}")

    if max_degree > 2:
        print("The polynomial degree is strictly greater than 2, I can't solve.")
        return

    a = coeffs.get(2, 0)
    b = coeffs.get(1, 0)
    c = coeffs.get(0, 0)

    degree = get_degree(a, b, c)

    if degree == 0:
        if abs(c) < EPS:
            print("All real numbers are solution.")
        else:
            print("No solution.")
        return

    if degree == 1:
        x = -c / b
        print("The solution is:")
        print(f"{x:.6f}")
        return

    delta = b * b - 4 * a * c

    if abs(delta) < EPS:
        print("Discriminant is zero, the equation has one solution:")
        print(f"{(-b / (2 * a)):.6f}")

    elif delta > 0:
        sqrt_delta = my_sqrt(delta)
        x1 = (-b - sqrt_delta) / (2 * a)
        x2 = (-b + sqrt_delta) / (2 * a)

        print("Discriminant is strictly positive, the two solutions are:")
        for s in sorted([x1, x2], reverse=True):
            print(f"{s:.6f}")
    else:
        solve_complex(a, b, delta)


# ------------------ Main ------------------

def main():
    if len(sys.argv) == 1:
        eq = input("Enter equation: ")
    else:
        eq = sys.argv[1]

    eq = eq.replace(" ", "")
    left, right = eq.split("=")

    left = left.replace("-", "+-")
    right = right.replace("-", "+-")

    terms = left.split("+")
    for t in right.split("+"):
        if not t:
            continue
        if t[0] == "-":
            terms.append(t[1:])
        else:
            terms.append("-" + t)

    coeffs, max_degree = parse_terms(terms)

    solve_polynomial(coeffs, max_degree)


if __name__ == "__main__":
    main()