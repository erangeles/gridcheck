# GridCheck · Single-outage sizing

Can a model find the largest generator that fits after any one line goes offline? This public benchmark contains 12 synthetic two-bus problems, an exact grader and boundary tests. Python 3.9+ is the only dependency.

[Try the first case in your browser](https://gridcheck.ai/?ref=github#try) · [Larger AC studies and circuit methodology](https://gridcheck.ai/methods?ref=github)

## Run locally

```sh
python3 gridcheck.py > tasks.json
python3 gridcheck.py GC-01 100
python3 -m unittest
```

For GC-01 the existing export is 10 MW. With line B offline, line C carries 5/6 of total exports. Adding 100 MW puts 91.67 MW on C, over its 86 MW rating. Adding 93 MW passes every case. Adding 94 MW fails.

## Evaluation protocol

Send the instructions in tasks.json followed by one task object per fresh conversation. Keep answers and grader output hidden during the first attempt. Parse a reply of decimal digits after trimming whitespace as an integer. Score invalid outputs zero. Call gridcheck.grade(task, answer) and average the binary score across all 12 tasks. Report the model version, tool access, sampling settings and date. To study feedback separately, return only the verdict, limiting outage, limiting line, flow and rating. Report second attempts separately, since the full grader output includes the answer.

The approximation treats parallel lines as lossless, with fixed flow shares proportional to inverse reactance. The grader checks the intact case and each single outage with exact fractions. A null outage means the intact case set the limit. Ties show the first limiting constraint.

These public practice cases are separate from the tasks in the published GridCheck results. They omit voltage, reactive power, dynamics and network-wide redispatch. Do not use them for engineering decisions. Scores on this small public set cannot establish generalization.
