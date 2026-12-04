"""Test di autovalutazione per prodotti, MSE e cross-entropy."""

import math
import unittest

from implementazione import cross_entropy, matmul, matvec, mse


class TestProdotti(unittest.TestCase):
    def test_matvec_rettangolare(self):
        matrix = [[1, -3, 2], [4, 0, -1]]
        self.assertEqual(matvec(matrix, [2, -1, 3]), [11, 5])

    def test_matvec_forme_incompatibili(self):
        with self.assertRaises(ValueError):
            matvec([[1, 2], [3, 4]], [5])

    def test_matmul_rettangolare(self):
        left = [[1, -3, 2], [4, 0, -1]]
        right = [[2, 0], [1, -1], [3, 2]]
        self.assertEqual(matmul(left, right), [[5, 7], [5, -2]])

    def test_matmul_forme_incompatibili(self):
        with self.assertRaises(ValueError):
            matmul([[1, 2, 3]], [[1, 0], [0, 1]])

    def test_matmul_righe_irregolari(self):
        with self.assertRaises(ValueError):
            matmul([[1, 2], [3, 4]], [[1, 0], [2]])


class TestFunzioniDiCosto(unittest.TestCase):
    def test_mse_media_e_gradiente(self):
        loss, grad = mse([2.0, -1.0], [0.0, 0.0])
        self.assertAlmostEqual(loss, 2.5)
        self.assertEqual(list(grad), [2.0, -1.0])

    def test_cross_entropy_caso_uniforme(self):
        loss, grad = cross_entropy([[0.0, 0.0], [0.0, 0.0]], [0, 1])
        self.assertAlmostEqual(loss, math.log(2.0))
        self.assertEqual([list(row) for row in grad], [[-0.25, 0.25], [0.25, -0.25]])

    def test_cross_entropy_stabilita_e_invarianza(self):
        labels = [2, 0]
        loss, grad = cross_entropy([[1.0, 2.0, -1.0], [2.0, -1.0, 1.0]], labels)
        shift_loss, shift_grad = cross_entropy(
            [[1001.0, 1002.0, 999.0], [-998.0, -1001.0, -999.0]], labels
        )
        self.assertTrue(math.isfinite(shift_loss))
        self.assertAlmostEqual(loss, shift_loss)
        self.assertEqual(len(grad), len(labels))
        self.assertEqual(len(shift_grad), len(labels))
        for row, shifted in zip(grad, shift_grad):
            self.assertEqual(len(row), 3)
            self.assertEqual(len(shifted), 3)
            self.assertAlmostEqual(sum(shifted), 0.0)
            for value, shifted_value in zip(row, shifted):
                self.assertTrue(math.isfinite(shifted_value))
                self.assertAlmostEqual(value, shifted_value)

    def test_cross_entropy_label_fuori_intervallo(self):
        for label in (-1, 2):
            with self.subTest(label=label), self.assertRaises(ValueError):
                cross_entropy([[2.0, 0.0]], [label])

    def test_mse_gradiente_con_differenze_finite(self):
        values = [0.4, -0.8, 1.7]
        targets = [-1.0, 0.2, 2.0]
        _, gradient = mse(values, targets)
        self.assertEqual(len(gradient), len(values))
        h = 1e-5
        for index, derivative in enumerate(gradient):
            above, below = values.copy(), values.copy()
            above[index] += h
            below[index] -= h
            numeric = (mse(above, targets)[0] - mse(below, targets)[0]) / (2 * h)
            self.assertAlmostEqual(derivative, numeric, delta=1e-6)

    def test_cross_entropy_gradiente_con_differenze_finite(self):
        values = [[0.4, -0.8, 1.7], [-0.5, 0.1, 0.0]]
        labels = [2, 0]
        _, gradient = cross_entropy(values, labels)
        h = 1e-5
        for row in range(len(values)):
            for column in range(len(values[row])):
                above = [item.copy() for item in values]
                below = [item.copy() for item in values]
                above[row][column] += h
                below[row][column] -= h
                numeric = (cross_entropy(above, labels)[0] - cross_entropy(below, labels)[0]) / (2 * h)
                self.assertAlmostEqual(gradient[row][column], numeric, delta=1e-6)


if __name__ == "__main__":
    unittest.main()
