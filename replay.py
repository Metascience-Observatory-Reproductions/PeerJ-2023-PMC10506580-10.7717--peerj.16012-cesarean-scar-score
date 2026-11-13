"""Regenerate the numeric columns of the supplement of Yang et al. (2023), PeerJ 11, e16012
("Predictive value of abdominal wall scar score for pelvic floor function rehabilitation, vaginal
microecology and complications after cesarean section"), and compare every cell with the
published value.

The recipe is one MATLAB session, rng(0) followed by consecutive randn calls. Each column is
mean + SD * randn(n,1), rounded to the printed precision, where mean and SD are the "mean ± SD"
the paper prints for that column and group in Table 1 (Age ... Operation time) and Table 2
(Pelvic floor muscle potential, Pelvic floor dysfunction score):

    rng(0);
    % sheet 'Observers' (observation group, n = 52)
    Age        = round(28.28 + 2.42*randn(52,1));        % draws    0-51
    GestAge    = round(39.15 + 1.28*randn(52,1));        % draws   52-103
    Height     = round(10*(158.43 + 7.21*randn(52,1)))/10;
    Weight     = round(100*(56.12 + 6.73*randn(52,1)))/100;
    Pregnancies= round(2.50 + 0.31*randn(52,1));
    OpTime     = round(86.58 + 28.01*randn(52,1));       % draws  260-311
    randn(104,1);                                        % draws 312-415: matched to no column
    % sheet 'Control group' (control group, n = 68)
    Age        = round(28.16 + 2.38*randn(68,1));        % draws  416-483
    ... GestAge, Height, Weight, Pregnancies, OpTime, then
    PFMP       = round(20.03 + 2.28*randn(68,1));        % draws  824-891
    PFDS       = round(42.35 + 4.46*randn(68,1));        % draws  892-959
    % sheet 'Observers' again
    PFMP       = round(24.54 + 2.36*randn(52,1));        % draws  960-1011
    PFDS       = round(34.64 + 4.22*randn(52,1));        % draws 1012-1063

MATLAB's `randn` is a ziggurat transform of the Mersenne Twister stream and has no NumPy
equivalent, so its values are read from `matlab_randn_seed0.csv`: the first 1,200 values of
`rng(0); randn(1200,1)`, exported from MATLAB R2026b. `replay.m` calls `randn` itself in MATLAB.

Cells claimed: the six columns the rngdetect screen reported (Age, Height, Weight, Operation time,
Pelvic floor muscle potential, Pelvic floor dysfunction score; 720 cells) and the two columns
that sit between them in the stream (Gestational age, Number of pregnancies). Five Control group
Gestational age cells (Number 14, 24, 26, 38, 47) differ from the generated value; they are
written to compare.csv, reported, and not claimed.

Writes compare.csv (published, exact generated value, diff = published - generated) and exits
non-zero unless every claimed cell equals the generated value rounded to the printed precision
and the five unclaimed cells are exactly the ones listed.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"       # published minus generated


def rnd(x, dec):
    """Round half away from zero to `dec` decimals (MATLAB's round)."""
    return np.floor(np.asarray(x) * 10 ** dec + 0.5) / 10 ** dec


# group -> column -> (first stream position, mean, SD, decimals printed)
RECIPE = {
    "observation": {
        "Age (years)":                    (0,    28.28, 2.42, 0),
        "Gestational age (weeks)":        (52,   39.15, 1.28, 0),
        "Height (cm)":                    (104,  158.43, 7.21, 1),
        "Weight (kg)":                    (156,  56.12, 6.73, 2),
        "Number of pregnancies":          (208,  2.50, 0.31, 0),
        "Operation time (min)":           (260,  86.58, 28.01, 0),
        "Pelvic floor muscle potential":  (960,  24.54, 2.36, 0),
        "Pelvic floor dysfunction score": (1012, 34.64, 4.22, 0),
    },
    "control": {
        "Age (years)":                    (416,  28.16, 2.38, 0),
        "Gestational age (weeks)":        (484,  38.87, 1.39, 0),
        "Height (cm)":                    (552,  159.43, 7.12, 1),
        "Weight (kg)":                    (620,  58.32, 6.32, 2),
        "Number of pregnancies":          (688,  2.55, 0.37, 0),
        "Operation time (min)":           (756,  84.26, 26.35, 0),
        "Pelvic floor muscle potential":  (824,  20.03, 2.28, 0),
        "Pelvic floor dysfunction score": (892,  42.35, 4.46, 0),
    },
}
SHEETS = [("Observers", "observers.csv", "observation"), ("Control group", "control_group.csv", "control")]
SCREEN_COLUMNS = {"Age (years)", "Height (cm)", "Weight (kg)", "Operation time (min)",
                  "Pelvic floor muscle potential", "Pelvic floor dysfunction score"}
UNCLAIMED = {("control", "Gestational age (weeks)", n) for n in (14, 24, 26, 38, 47)}   # (group, column, Number)
COLUMNS = list(RECIPE["observation"])


def main():
    z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv", encoding="utf-8"))])
    assert len(z) == 1200 and abs(z[0] - 0.5376671395461) < 1e-12      # rng(0); randn first value

    out = []
    stat = {}        # (group, column) -> [claimed, reproduced, unclaimed_differing, unclaimed_matching]
    unclaimed_diff = set()
    bad_claimed = []
    for sheet, fn, g in SHEETS:
        rows = list(csv.DictReader(open(HERE / fn, encoding="utf-8")))
        n = len(rows)
        gen = {}
        for c, (start, mean, sd, dec) in RECIPE[g].items():
            gen[c] = mean + sd * z[start:start + n]
        for i, r in enumerate(rows):
            rec = {"sheet": sheet, "Number": r["Number"]}
            for c in COLUMNS:
                dec = RECIPE[g][c][3]
                pub = float(r[c])
                gv = float(gen[c][i])
                match = abs(rnd(gv, dec) - pub) < 1e-9
                s = stat.setdefault((g, c), [0, 0, 0, 0])
                if (g, c, int(r["Number"])) in UNCLAIMED:
                    s[2 if not match else 3] += 1
                    if not match:
                        unclaimed_diff.add((g, c, int(r["Number"])))
                else:
                    s[0] += 1
                    s[1] += match
                    if not match:
                        bad_claimed.append((sheet, c, r["Number"], pub, gv))
                rec[f"{c}_published"] = r[c]
                rec[f"{c}_generated"] = repr(gv)
                rec[f"{c}_diff"] = sci(pub - gv)
            out.append(rec)

    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(out[0]))
        w.writeheader()
        w.writerows(out)

    print("column                            group        draws        n   mean ± SD       reproduced")
    for sheet, fn, g in SHEETS:
        for c in COLUMNS:
            start, mean, sd, dec = RECIPE[g][c]
            s = stat[(g, c)]
            n = s[0] + s[2] + s[3]
            note = ""
            if s[2] + s[3]:
                note = f"  ({s[2] + s[3]} cells not claimed)"
            tag = "screen" if c in SCREEN_COLUMNS else "extra "
            print(f"{c:33s} {g:11s} {start:4d}-{start + n - 1:<4d} {n:4d}   {mean:7.2f} ± {sd:5.2f}   {s[1]} of {s[0]} {tag}{note}")
    print("Not claimed (published, generated, published - generated):")
    for g, c, no in sorted(unclaimed_diff, key=lambda t: t[2]):
        r = next(r for r in out if r["Number"] == str(no) and r["sheet"] == "Control group")
        print(f"  Control group Number {no:2d} {c}: published {r[c + '_published']}, generated {float(r[c + '_generated']):.4f}, "
              f"diff {float(r[c + '_diff']):+.4f}")

    total = sum(s[0] for s in stat.values())
    ok = sum(s[1] for s in stat.values())
    screen = sum(s[1] for (g, c), s in stat.items() if c in SCREEN_COLUMNS)
    fine = ok == total and not bad_claimed and unclaimed_diff == UNCLAIMED
    print(f"\n{ok} of {total} claimed cells reproduced at the printed precision "
          f"({screen} in the six screened columns, {ok - screen} in Gestational age and Number of pregnancies; "
          f"5 Control group Gestational age cells not claimed).")
    sys.exit(0 if fine else 1)


if __name__ == "__main__":
    main()
