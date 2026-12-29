"""Examples and boundary tests for the study planner."""

import subprocess
import sys
import unittest
from pathlib import Path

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


class CommandLineTests(unittest.TestCase):
    def run_planner(self, *args):
        script = Path(__file__).with_name("study_plan.py")
        return subprocess.run(
            [sys.executable, "-B", str(script), *args],
            capture_output=True,
            text=True,
        )

    def test_negative_break_prints_an_error_and_no_schedule(self):
        result = self.run_planner("50", "--break-minutes", "-1")
        self.assertEqual(result.returncode, 2)
        self.assertIn("break length cannot be negative", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_zero_break_matches_the_default(self):
        default = self.run_planner("50")
        zero = self.run_planner("50", "--break-minutes", "0")
        self.assertEqual(default.returncode, 0)
        self.assertEqual(zero.returncode, 0)
        self.assertEqual(zero.stdout, default.stdout)
        self.assertNotIn("Break", zero.stdout)
        self.assertIn("Total elapsed: 50 min", zero.stdout)

    def test_printed_schedule_ends_with_focus_and_counts_only_two_breaks(self):
        result = self.run_planner("60", "--break-minutes", "5")
        self.assertEqual(result.returncode, 0)
        rows = result.stdout.splitlines()
        self.assertEqual(
            [row.split()[0] for row in rows[:-2]],
            ["Focus", "Break", "Focus", "Break", "Focus"],
        )
        self.assertEqual(rows[-2:], ["Total focus: 60 min", "Total elapsed: 70 min"])


if __name__ == "__main__":
    unittest.main()
