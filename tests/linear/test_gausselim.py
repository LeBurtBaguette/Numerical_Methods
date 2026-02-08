import numpy as np
from nm.linear import gauss_elim


def test_gauss_elim_solves_simple_system():
    A = np.array([[2., 1.],
                  [1., 3.]])
    b = np.array([1., 2.])

    x = gauss_elim(A, b)

    np.testing.assert_allclose(A @ x, b)


def test_gauss_elim_matches_numpy():
    rng = np.random.default_rng(0)
    A = rng.random((5, 5))
    b = rng.random(5)

    x = gauss_elim(A, b)
    x_ref = np.linalg.solve(A, b)

    np.testing.assert_allclose(x, x_ref, rtol=1e-10)


if __name__ == "__main__":
    test_gauss_elim_solves_simple_system()
    test_gauss_elim_matches_numpy()
    print("All tests passed!")