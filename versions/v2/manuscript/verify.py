from fractions import Fraction as Q


def multiply(left, right):
    return [[sum(first * second for first, second in zip(row, col))
             for col in zip(*right)] for row in left]


def commutator(left, right):
    return [[first - second for first, second in zip(row_one, row_two)]
            for row_one, row_two in zip(multiply(left, right), multiply(right, left))]


def diagonal(entries):
    return [[entry if row == col else 0 for col in range(len(entries))]
            for row, entry in enumerate(entries)]


def check(condition, description):
    if not condition:
        raise ValueError(description)


def sum_squares(matrix):
    return sum(entry**2 for row in matrix for entry in row)


def add_scaled(matrix, scale, direction):
    return [[entry + scale * delta for entry, delta in zip(old, disp)]
            for old, disp in zip(matrix, direction)]


def main():
    steps = [Q(index, 8) for index in range(-16, 17)]
    for dimension in range(2, 9):
        centered = diagonal([Q(1, 2), Q(-1, 2)] + [0] * (dimension - 2))
        generator = diagonal([0] * dimension)
        generator[0][1], generator[1][0] = 1, -1
        tangent = commutator(generator, centered)
        double = commutator(generator, tangent)
        check(double == diagonal([-2, 2] + [0] * (dimension - 2)), 'Double commutator')
        for step in steps:
            line = [[entry + step * delta for entry, delta in zip(old, disp)]
                    for old, disp in zip(centered, tangent)]
            square = Q(1, 4) + step**2
            check(multiply(line, line) == diagonal([square, square] + [0] * (dimension - 2)),
                  'Commutator-line Gram matrix')
            check((square > Q(1, 4)) == (step != 0), 'Strict radius increase')
            double_line = [[entry - step * delta for entry, delta in zip(old, disp)]
                           for old, disp in zip(centered, double)]
            radius = max(abs(double_line[index][index]) for index in range(dimension))
            check(radius == abs(Q(1, 2) + 2 * step), 'Double-commutator radius')
            check((radius <= Q(1, 2)) == (Q(-1, 2) <= step <= 0), 'Flat interval')
        dense_generator = [[Q(col - row, row + col + 1) for col in range(dimension)]
                           for row in range(dimension)]
        frobenius_base = diagonal([Q(1, 4), Q(-1, 4)] + [0] * (dimension - 2))
        frobenius_base[0][1] = frobenius_base[1][0] = Q(1, 4)
        frobenius_tangent = commutator(dense_generator, frobenius_base)
        frobenius_double = commutator(dense_generator, frobenius_tangent)
        original_square = sum_squares(frobenius_base)
        tangent_square = sum_squares(frobenius_tangent)
        double_square = sum_squares(frobenius_double)
        check(original_square == Q(1, 4) and tangent_square > 0 and double_square > 0,
              'Frobenius boundary and noncommutation')
        left_endpoint = -2 * tangent_square / double_square
        for step in steps:
            first_square = sum_squares(add_scaled(frobenius_base, step, frobenius_tangent))
            second_square = sum_squares(add_scaled(frobenius_base, -step, frobenius_double))
            check(first_square == original_square + step**2 * tangent_square,
                  'Frobenius first line')
            check((first_square > original_square) == (step != 0), 'Frobenius strict increase')
            check(second_square == original_square + 2 * step * tangent_square + step**2 * double_square,
                  'Frobenius second line')
            check((second_square <= original_square) == (left_endpoint <= step <= 0),
                  'Frobenius flat interval')
        check(sum_squares(add_scaled(frobenius_base, -left_endpoint, frobenius_double))
              == original_square, 'Frobenius left endpoint')
    print('Exact rational checks: dimensions 2 through 8, 33 steps k/8 with -16 <= k <= 16.')
    print('The commutator-line Gram matrix and the double-commutator radius agree with the formulas.')
    print('The tested steps agree with strict increase off zero and with the stated flat interval, respectively.')
    print('Both squared Frobenius-radius identities and the flat-interval tests hold for the dense real skew-symmetric generators tested.')


if __name__ == '__main__':
    main()
