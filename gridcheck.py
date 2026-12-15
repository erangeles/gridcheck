"""Small synthetic N-1 benchmark. Python 3.9+, standard library only."""
import argparse
import json
from fractions import Fraction

RULES = ("Two buses are connected by parallel lines. All generation is exported. "
         "For the intact network and every single-line outage, divide total MW "
         "among surviving lines in proportion to their weights (inverse reactances). "
         "Each flow must be <= its line's MW rating. Find the maximum additional "
         "whole MW above existing exports. Return only a nonnegative integer.")


def grade(case, answer):
    if type(answer) is not int or answer < 0:
        raise ValueError("Expected a nonnegative whole number of MW")
    lines = case["lines"]
    bounds = []
    for outage in [None, *lines]:
        active = [line for line in lines if line != outage]
        total = sum(lines[i]["weight"] for i in active)
        for i in active:
            share = Fraction(lines[i]["weight"], total)
            bounds.append((lines[i]["rating_mw"] / share, outage, i, share))
    limit, outage, line, share = min(bounds, key=lambda row: row[0])
    best = int(limit) - case["existing_mw"]
    flow = (answer + case["existing_mw"]) * share
    return dict(score=int(answer == best), maximum_additional_mw=best,
                verdict="overload" if answer > best else "spare capacity" if answer < best else "optimal",
                limiting_outage=outage, limiting_line=line, flow_mw=float(flow),
                rating_mw=lines[line]["rating_mw"])


def cases(start=0, count=12):
    for n in range(start, start + count):
        lines = {chr(65+i): dict(weight=1+(n*(i+1)+i*i)%5, rating_mw=60+(17*n+13*i)%65)
                 for i in range(3+n%3)}
        yield dict(id=f"GC-{n+1:02}", existing_mw=10+n%31, lines=lines)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=RULES)
    p.add_argument("case", nargs="?", help="e.g. GC-01")
    p.add_argument("answer", nargs="?", type=int)
    args = p.parse_args()
    tasks = {c["id"]: c for c in cases()}
    if not args.case:
        print(json.dumps(dict(instructions=RULES, tasks=list(tasks.values())), indent=2))
    elif args.case not in tasks or args.answer is None or args.answer < 0:
        p.error("Use GC-01 through GC-12 and a nonnegative integer answer")
    else:
        print(json.dumps(grade(tasks[args.case], args.answer), indent=2))
