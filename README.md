# Study Session Planner

Turn a study goal into a timetable from the command line. For example, if you
have 60 minutes of reading to do, two 25-minute blocks leave 10 minutes for
the last chapter. The planner keeps those 10 minutes in the schedule.

## Plan a session

Use Python 3.10 or newer. All dependencies come with Python.

```sh
python study_plan.py 60
```

```text
Focus 1     0 -   25 min
Focus 2    25 -   50 min
Focus 3    50 -   60 min
Total focus: 60 min
```

Times show minutes since you started. Choose a focus target from 1 to 1,440
minutes. Use `--block` to set a positive whole number of minutes per block.
For example, `python study_plan.py 45 --block 15` makes three equal blocks.

## Run the tests

```sh
python -m unittest -v
```
