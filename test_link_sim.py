import unittest
from link_sim import link

class LinkTest(unittest.TestCase):
    def test_distance_doubling(self):
        a, b = [link(d, 2.4e9, 10, 0, 0, -90) for d in (100, 200)]
        self.assertAlmostEqual(b[0] - a[0], 6.0206, places=3)
        self.assertGreaterEqual(b[3], a[3])
    def test_invalid_distance(self):
        with self.assertRaises(ValueError):
            link(0, 2.4e9, 10, 0, 0, -90)
    def test_gain_improves_snr(self):
        self.assertAlmostEqual(link(100, 2.4e9, 10, 3, 0, -90)[2] -
                               link(100, 2.4e9, 10, 0, 0, -90)[2], 3)
if __name__ == "__main__":
    unittest.main()
