"""Narrow guardrails for the revised ending; not historical/legal validation."""
import datetime
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class RecentContinuityTests(unittest.TestCase):
    def text(self, name):
        return (ROOT / 'manuscript' / name).read_text(encoding='utf-8')

    def test_calendar_and_account_arithmetic(self):
        for date, day in [((1879, 4, 18), 4), ((1879, 4, 21), 0),
                          ((1879, 11, 17), 0), ((1880, 1, 22), 3),
                          ((1881, 4, 25), 0), ((1881, 6, 20), 0),
                          ((1881, 8, 4), 3), ((1881, 10, 17), 0),
                          ((1881, 10, 18), 1), ((1881, 10, 19), 2),
                          ((1881, 11, 10), 3), ((1881, 11, 11), 4)]:
            self.assertEqual(datetime.date(*date).weekday(), day)
        self.assertEqual(500 + 200 - 50, 650)
        self.assertEqual(600 - 150 - 25 - 200 - 150, 75)
        self.assertEqual(75 + 160 + 150 + 500 - 175 - 110 - 50 - 100 - 300 - 40 - 55 - 25 - 10 - 10, 10)
        self.assertEqual(50000 - 44900 - 1000 - 700 - 25, 3375)

    def test_deputy_pistol_handoff_is_shown(self):
        death = self.text('16-first-blood.md')
        aftermath = self.text('17-the-letters.md')
        self.assertIn('Joshua put it back in the holster', death)
        self.assertIn('I moved his pistol into the holster too', aftermath)

    def test_deputy_paper_and_prior_interest_payments(self):
        death = self.text('16-first-blood.md')
        self.assertIn('put it in the deputy’s pocket', death)
        self.assertIn('The paper was in the deputy’s pocket', death)
        self.assertIn('put it back in his pocket', self.text('17-the-letters.md'))
        self.assertEqual(24 - 18, 6)
        self.assertEqual(6 + 24 - 10, 20)
        self.assertEqual(20 + 24 + 400 + 5, 449)
        sale = self.text('27-the-mill-sold.md')
        self.assertIn('six unpaid dollars and another year’s interest had made thirty', sale)
        self.assertIn('Twenty remained after that payment', sale)

    def test_matthew_earlier_choice_and_later_letter(self):
        earlier = self.text('13-johnson-city.md')
        later = self.text('28-the-far-side-of-the-ridge.md')
        self.assertIn('without asking for paper', earlier)
        self.assertIn('At the yard he had chosen not to send his direction', later)
        self.assertIn('He gave her the letter. She laid it with the parcel', later)

    def test_ending_distinguishes_unresolved_questions(self):
        epilogue = self.text('epilogue.md')
        self.assertIn('did not determine the questions arising from the firing', epilogue)
        self.assertIn('the tract remains in contest', epilogue)
        self.assertIn('*person unknown*', epilogue)
        self.assertIn('From *A History of Mitchell County*, 1896:', epilogue)
        self.assertIn('THE BOY BANDIT OF THE BLUE RIDGE', epilogue)
        ambush = self.text('21-the-ambush.md')
        self.assertIn('I did not see either one fire.', ambush)
        hearing = self.text('26-did-she-know.md')
        self.assertIn('in advance for that night’s room', hearing)
        self.assertIn('No final decision on either tract was announced.', hearing)
        matthew = self.text('28-the-far-side-of-the-ridge.md')
        self.assertIn('He gave her the letter. She laid it with the parcel', matthew)

if __name__ == '__main__':
    unittest.main()
