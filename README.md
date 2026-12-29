# Study Session Planner

Turn a study goal into a timetable from the command line. For example, if you
have 60 minutes of reading to do, two 25-minute blocks leave 10 minutes for
the last chapter. The planner keeps those 10 minutes in the schedule.

## Plan a session

Use Python 3.10 or newer. All dependencies come with Python.

```sh
python study_plan.py 60 --break-minutes 5
```

```text
Focus 1     0 -   25 min
Break      25 -   30 min
Focus 2    30 -   55 min
Break      55 -   60 min
Focus 3    60 -   70 min
Total focus: 60 min
Total elapsed: 70 min
```

Times show minutes since you started. The two five-minute breaks add ten
minutes to the session. The final focus block ends the session.

| Argument | Whole minutes | Default |
| --- | --- | --- |
| `focus` | 1 to 1,440 minutes of study | Required |
| `--block` | At least 1 minute per full block | 25 |
| `--break-minutes` | 0 or more minutes between blocks | 0 |

For three equal blocks without breaks, run `python study_plan.py 45 --block 15`.

## Run the tests

```sh
python -m unittest -v
```
