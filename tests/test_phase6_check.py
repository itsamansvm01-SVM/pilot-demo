import unittest
from phase6_check import pi_shield_status

class TestPhase6Check(unittest.TestCase):
    def test_pi_shield_status(self):
        self.assertEqual(pi_shield_status(), "phase6-control-plane-sealed")

if __name__ == "__main__":
    unittest.main()
