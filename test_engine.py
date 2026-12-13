import unittest
from engine import register, review

class RSVPTests(unittest.TestCase):
    def setUp(self):
        self.records, self.logs = [], []
    def add(self, email, **kwargs):
        return register(self.records, self.logs, 'Demo User', email, **kwargs)
    def test_valid_and_duplicate(self):
        self.assertEqual(self.add('a@example.com'), 'Confirmed')
        self.assertEqual(self.add(' A@EXAMPLE.COM '), 'Duplicate')
        self.assertEqual(len(self.records), 1)
    def test_invalid(self):
        self.assertEqual(self.add('bad-email'), 'Invalid input')
        self.assertEqual(len(self.records), 0)
    def test_capacity(self):
        for email in ('a@example.com', 'b@example.com'):
            self.assertEqual(self.add(email), 'Confirmed')
        self.assertEqual(self.add('c@example.com'), 'Waitlisted')
        self.assertEqual(sum(r['status']=='Confirmed' for r in self.records), 2)
    def test_review_and_guard(self):
        self.assertEqual(self.add('a@example.com', exception=True), 'Human review')
        self.add('b@example.com')
        self.add('c@example.com')
        self.assertEqual(review(self.records, self.logs, 'a@example.com', True), 'Waitlisted')
    def test_pause(self):
        self.add('a@example.com', exception=True)
        self.assertEqual(self.add('b@example.com', enabled=False), 'Paused')
        self.assertEqual(review(self.records, self.logs, 'a@example.com', True, enabled=False), 'Paused')
        self.assertEqual(len(self.records), 1)
        self.assertEqual(self.records[0]['status'], 'Human review')

if __name__ == '__main__':
    unittest.main()
