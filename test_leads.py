import unittest
import leads


class Export(unittest.TestCase):
    def test_demo(self):
        self.assertEqual(
            [r['title'] for r in leads.demo()],
            [
                'U.S. Electric Contractors',
                'Max electrical services',
                'A-One Electric',
                'Dunman Electric',
            ],
        )

    def test_live_settings(self):
        data = leads.payload('hotels', 'Austin', 'us', 5)
        self.assertTrue(data['skipPreviouslyCollected'])
        self.assertFalse(data['reviewInsights'])
        self.assertEqual(data['maxResults'], 5)

    def test_sheet(self):
        self.assertEqual(leads.cell('=1'), "'=1")

    def test_delta(self):
        rows = [{'placeId': k} for k in ('old', 'new', 'new')]
        self.assertEqual(list(leads.delta(rows, {'old'})), [rows[1]])
