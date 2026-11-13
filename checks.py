"""Checks that need no random-number generator: what the supplement's rows say about the paper's
own tables, and how selective the stream match is.

    python checks.py

Reads observers.csv and control_group.csv (the two sheets of the supplement), paper_tables.csv
(Tables 1-4 as printed) and matlab_randn_seed0.csv.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent


def read(name):
    with open(HERE / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


OBS, CTL = read("observers.csv"), read("control_group.csv")
TAB = read("paper_tables.csv")
Z = np.array([float(r["randn"]) for r in read("matlab_randn_seed0.csv")])
GROUPS = {"control": CTL, "observation": OBS}   # the paper's names; the sheets are 'Control group', 'Observers'


def col(rows, name):
    return np.array([float(r[name]) for r in rows])


def pm(s):
    m, sd = s.split("±")
    return float(m), float(sd)


def trow(table, row, section=""):
    return next(r for r in TAB if r["table"] == table and r["row"] == row and r["section"] == section)


print("1. Table 1 and 2: mean ± SD as printed, against the mean and SD of the supplement's rows (n-1)")
T1 = [("Age (years)", "Age (years)"), ("Gestational weeks (weeks)", "Gestational age (weeks)"),
      ("Height (cm)", "Height (cm)"), ("Weight (kg)", "Weight (kg)"),
      ("Number of pregnancies", "Number of pregnancies"), ("Operation time (min)", "Operation time (min)")]
T2 = [("Pelvic floor muscle potential",) * 2, ("Pelvic floor dysfunction score",) * 2]
n_equal = 0
n_cells = 0
for tab, items in (("Table 1", T1), ("Table 2", T2)):
    for trname, cname in items:
        r = trow(tab, trname)
        for g, key in (("control", "control_group"), ("observation", "observation_group")):
            m, sd = pm(r[key])
            x = col(GROUPS[g], cname)
            same = round(x.mean(), 2) == m and round(x.std(ddof=1), 2) == sd
            n_equal += same
            n_cells += 1
            print(f"   {tab} {trname:32s} {g:11s} printed {m:7.2f} ± {sd:5.2f}   supplement {x.mean():7.2f} ± {x.std(ddof=1):5.2f}"
                  f"   {'equal' if same else 'differ'}")
print(f"   {n_equal} of {n_cells} printed mean ± SD pairs equal the supplement's own mean and SD to 2 decimals")

print("\n2. Reported t-values: from the printed mean ± SD, and from the supplement's rows")
for tab, items in (("Table 1", T1), ("Table 2", T2)):
    for trname, cname in items:
        r = trow(tab, trname)
        (m1, s1), (m2, s2) = pm(r["control_group"]), pm(r["observation_group"])
        tp = stats.ttest_ind_from_stats(m1, s1, 68, m2, s2, 52, equal_var=True)
        tw = stats.ttest_ind_from_stats(m1, s1, 68, m2, s2, 52, equal_var=False)
        td = stats.ttest_ind(col(CTL, cname), col(OBS, cname))
        print(f"   {trname:32s} reported |t| {r['statistic']:>7s}  from printed pooled {abs(tp.statistic):7.3f} Welch {abs(tw.statistic):7.3f}"
              f"   from supplement rows {abs(td.statistic):7.3f} (P {td.pvalue:.3f}, reported {r['P']})")

print("\n3. Tables 2-4 counts against the supplement's rows")
GRADE = ["0 Level", "Ⅰ Grade", "Ⅱ Grade", "Ⅲ Grade", "Ⅳ Grade", "Ⅴ Grade"]
T2ROWS = ["0 Level", "I Grade", "II Grade", "III Grade", "IV Grade", "V Grade"]
n_eq = n_tot = 0
for sec, cname in (("Class I muscle fiber strength grade",) * 2, ("Class II muscle fiber strength grade",) * 2):
    line = {}
    for g, key in (("control", "control_group"), ("observation", "observation_group")):
        printed = [int(trow("Table 2", lab, sec)[key]) for lab in T2ROWS]
        have = [sum(r[cname] == lab for r in GROUPS[g]) for lab in GRADE]
        line[g] = (printed, have)
        n_eq += sum(a == b for a, b in zip(printed, have))
        n_tot += 6
        print(f"   Table 2 {sec.split()[1]:2s} {g:11s} printed {printed}  supplement {have}")
for sec, cname in (("pH", "PH"), ("H2O2", "H2O2"), ("LE", "LE"), ("SNA", "SNA"), ("β-GD", "β-GD"), ("NAG", "NAG")):
    for g, key in (("control", "control_group"), ("observation", "observation_group")):
        printed = [int(trow("Table 3", lab, sec)[key]) for lab in ("Normal", "Abnormal")]
        have = [sum(r[cname] == lab for r in GROUPS[g]) for lab in ("Normal", "Abnormal")]
        n_eq += sum(a == b for a, b in zip(printed, have))
        n_tot += 2
        print(f"   Table 3 {sec:5s} {g:11s} printed Normal/Abnormal {printed}  supplement {have}")
print(f"   {n_eq} of {n_tot} printed counts in Tables 2 and 3 equal the supplement's counts")

print("\n4. Chi-square tests recomputed from the printed counts (Pearson, no continuity correction)")
def chi(table):
    t = np.array(table)
    return stats.chi2_contingency(t, correction=False)[:2]
for sec in ("Class I muscle fiber strength grade", "Class II muscle fiber strength grade"):
    tab = [[int(trow("Table 2", lab, sec)[k]) for k in ("control_group", "observation_group")] for lab in T2ROWS]
    c, p = chi(tab)
    print(f"   Table 2 {sec[:14]}: chi2 {c:.3f} (reported {trow('Table 2', '0 Level', sec)['statistic']})")
for sec in ("pH", "H2O2", "LE", "SNA", "β-GD", "NAG"):
    tab = [[int(trow("Table 3", lab, sec)[k]) for k in ("control_group", "observation_group")] for lab in ("Normal", "Abnormal")]
    c, p = chi(tab)
    print(f"   Table 3 {sec:5s}: chi2 {c:.3f}, P {p:.3f} (reported {trow('Table 3', 'Normal', sec)['statistic']}, P {trow('Table 3', 'Normal', sec)['P']})")

print("\n5. Table 4 (complications) and the supplement's Complication column")
for g, key in (("control", "control_group"), ("observation", "observation_group")):
    parts = [int(trow("Table 4", r)[key]) for r in ("Postpartum hemorrhage", "Puerperal infection", "Abdominal incision infection")]
    tot = trow("Table 4", "Total incidence (%)")[key]
    cnt = {}
    for r in GROUPS[g]:
        if r["Complication"]:
            cnt[r["Complication"]] = cnt.get(r["Complication"], 0) + 1
    print(f"   {g:11s} rows printed {parts} (sum {sum(parts)}), 'Total incidence' printed {tot}; supplement: {cnt or 'none'} (sum {sum(cnt.values())})")

ct = [10, 68 - 10]; ot = [1, 52 - 1]
c, p = chi([ct, ot])
print(f"   chi2 from the printed totals (10 of 68 against 1 of 52): {c:.3f}, P {p:.3f} (printed {trow('Table 4', 'Total incidence (%)')['statistic']}, P {trow('Table 4', 'Total incidence (%)')['P']})")
c, p = chi([[7, 61], [2, 50]])
print(f"   chi2 from the printed row counts (7 of 68 against 2 of 52): {c:.3f}, P {p:.3f}")

print("\n6. Inclusion criteria quoted in Methods against the supplement")
print('   "(1) gestational age was 37–42 weeks"')
for g in GROUPS:
    x = col(GROUPS[g], "Gestational age (weeks)")
    out = [(r["Number"], r["Gestational age (weeks)"]) for r in GROUPS[g] if not 37 <= float(r["Gestational age (weeks)"]) <= 42]
    print(f"   {g:11s}: range {x.min():.0f}-{x.max():.0f}; rows outside 37-42: {out or 'none'}")
print('   "(2) those with only one previous cesarean section ..." (at least 2 pregnancies, counting this one)')
for g in GROUPS:
    x = col(GROUPS[g], "Number of pregnancies")
    print(f"   {g:11s}: Number of pregnancies values {[int(v) for v in sorted(set(x))]}; rows with 1: {int((x == 1).sum())}")

print("\n7. How selective is each stream match? (draws 1-1200 of the MATLAB export, every possible start position)")
# recipe parameters are the printed Table 1 / Table 2 mean and SD; see replay.py
COLS_OBS = ["Age (years)", "Gestational age (weeks)", "Height (cm)", "Weight (kg)", "Number of pregnancies",
            "Operation time (min)", "Pelvic floor muscle potential", "Pelvic floor dysfunction score"]
import importlib.util
spec = importlib.util.spec_from_file_location("replay_recipe", HERE / "replay.py")
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)
for sheet, g in (("Observers", "observation"), ("Control group", "control")):
    n = len(GROUPS[g])
    for cname, (start, mean, sd, dec) in rp.RECIPE[g].items():
        x = col(GROUPS[g], cname)
        best = None
        for off in range(0, len(Z) - n + 1):
            gen = rp.rnd(mean + sd * Z[off:off + n], dec)
            bad = int((np.abs(gen - x) > 1e-9).sum())
            if off == start:
                at = bad
            elif best is None or bad < best[0]:
                best = (bad, off)
        print(f"   {sheet:13s} {cname:32s} start {start:4d}: {at:2d} of {n} cells differ; "
              f"fewest differing at any other start: {best[0]} (start {best[1]})")

print("\n8. Stream positions between the matched blocks")
print("   Observers: draws 0-311 hold Age, Gestational age, Height, Weight, Number of pregnancies, Operation time (52 each);")
print("   draws 312-415 (104 = 2 x 52) are matched to no column; Control group follows at 416-959 (8 columns x 68);")
print("   Observers 'Pelvic floor muscle potential' and 'Pelvic floor dysfunction score' follow at 960-1063.")
unused = Z[312:416]
best = max(abs(np.corrcoef(unused[i:i + 52], col(OBS, c))[0, 1])
           for c in COLS_OBS for i in (0, 52))
print(f"   largest |correlation| of draws 312-363 or 364-415 with any numeric Observers column: {best:.2f}")

print("\n9. Control group 'Gestational age (weeks)': the five cells not claimed in replay.py")
x = col(CTL, "Gestational age (weeks)")
m, sd = 38.87, 1.39
raw = m + sd * Z[484:484 + len(x)]
plain = rp.rnd(raw, 0)
clipped = np.clip(plain, 37, 42)      # the inclusion range quoted in Methods
print(f"   rounded only: {int((plain != x).sum())} of {len(x)} differ (Number {[int(i) + 1 for i in np.nonzero(plain != x)[0]]})")
print(f"   rounded, then limited to 37-42: {int((clipped != x).sum())} of {len(x)} differ (Number {[int(i) + 1 for i in np.nonzero(clipped != x)[0]]})")
for i in np.nonzero(plain != x)[0]:
    print(f"   Number {i + 1:2d}: published {x[i]:.0f}, generated {raw[i]:.4f}")
