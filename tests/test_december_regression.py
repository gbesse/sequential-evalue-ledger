import unittest
from sequential_evalue_ledger import run

class DecemberRegression(unittest.TestCase):
    def test_summary_retains_the_crossing_without_materializing_the_path(self):
        full=run({'events':[1]*30})
        summary=run({'events':[1]*30,'detail':'summary'})
        crossed=run({'events':[1]*30,'detail':'crossing'})
        self.assertEqual(full['first_threshold_crossing'],summary['first_threshold_crossing'])
        self.assertEqual(full['maximum_log_e_value'],summary['maximum_log_e_value'])
        self.assertEqual(summary['steps'],[])
        self.assertEqual(crossed['steps'],[full['steps'][full['first_threshold_crossing']-1]])
