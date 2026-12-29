"""Examples and boundary tests for the study planner."""

import unittest

from study_plan import Block, make_plan


class StudyPlanTests(unittest.TestCase):
    def test_default_blocks_keep_the_remainder(self):
        self.assertEqual(make_plan(60), [Block(0, 25), Block(25, 50), Block(50, 60)])

    def test_exact_multiple_has_no_empty_block(self):
        self.assertEqual(make_plan(30, 15), [Block(0, 15), Block(15, 30)])

    def test_short_target_fits_in_one_block(self):
        self.assertEqual(make_plan(10), [Block(0, 10)])

    def test_one_day_in_single_minutes(self):
        schedule = make_plan(1440, 1)
        self.assertEqual(len(schedule), 1440)
        self.assertEqual(schedule[-1], Block(1439, 1440))

    def test_breaks_shift_the_short_final_block(self):
        schedule = make_plan(60, block=25, pause=5)
        self.assertEqual(schedule, [Block(0, 25), Block(30, 55), Block(60, 70)])
        self.assertEqual(sum(slot.end - slot.start for slot in schedule), 60)

    def test_exact_multiple_has_only_one_gap_between_two_blocks(self):
        self.assertEqual(make_plan(50, 25, 5), [Block(0, 25), Block(30, 55)])

    def test_one_block_needs_no_break(self):
        self.assertEqual(make_plan(15, pause=5), [Block(0, 15)])

    def test_negative_break_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "break length"):
            make_plan(50, pause=-1)

    def test_invalid_lengths_are_rejected(self):
        for focus, block in [(0, 25), (-1, 25), (1441, 25), (30, 0), (30, -2)]:
            with self.subTest(focus=focus, block=block):
                with self.assertRaises(ValueError):
                    make_plan(focus, block)


if __name__ == "__main__":
    unittest.main()
