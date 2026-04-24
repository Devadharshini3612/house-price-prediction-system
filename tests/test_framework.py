import unittest
from src.dbms import get_session, Resource, Task
from src.greedy_allocation import greedy_allocation
from src.os_scheduling import schedule_tasks

class TestFramework(unittest.TestCase):
    def setUp(self):
        # Setup test data
        pass

    def test_allocation(self):
        # Test greedy allocation
        allocations = greedy_allocation()
        self.assertIsInstance(allocations, list)

    def test_scheduling(self):
        # Test scheduling
        schedule = schedule_tasks('fcfs')
        self.assertIsInstance(schedule, list)

if __name__ == '__main__':
    unittest.main()