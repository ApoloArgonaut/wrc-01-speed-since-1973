# 50 Years of Speed in the WRC

## Technical report

**Author:** Ezra Gonzalez
**Data:** 633 World Rally Championship events, 1973–2026
**Source:** [juwra.com](https://www.juwra.com), independent archive maintained by Jonkka
**Analysis date:** November 2026

---

## 1. Summary

This report documents the full process behind an analysis of speed evolution in the
WRC across 53 seasons. It does not stop at the findings: it covers the
methodological decisions, the discard criteria, the controls applied, and the
paths that were abandoned because they could not support a conclusion.

The starting question was how much faster a rally is today than in 1973. The raw
result is **+19.9 km/h** (81.2 → 101.1 km/h). Controlling for stage length, which
fell by 48% over the same period, the gain is **+16.5 km/h**.

Two secondary findings accompany the main result: snow went from the slowest
surface to the fastest, and finish rates roughly doubled. One negative result is
also documented: a 1981 difference-in-differences design intended to isolate the
effect of four-wheel drive found no identifiable effect.

---

## 2. Question and motivation

### 2.1 The question

How much faster is a WRC rally today than in 1973, and does that change survive
controlling for stage length?

Three secondary questions follow. Which surface saw the largest change. Whether
anything other than speed changed, such as reliability. And whether the arrival of
four-wheel drive in 1981 caused the jump of the 1980s.

### 2.2 Why the question is analysable

Rallying runs on public roads rather than a circuit. That produces over half a
century of official times measured on terrain that cannot be reproduced in a
laboratory. I know of no other sport with a comparable record: same measurement
format, changing conditions, fifty years of continuity.

That continuity is also the problem. A 1973 rally covered 574 timed kilometres on
average; a 2026 rally covers 298. Cars changed engines, tyres and regulations
several times. Group B was cancelled in 1986 after a series of fatal accidents.
Any direct 1973-to-2026 comparison mixes changes that happened independently.

The goal is not to isolate each factor, which these data cannot do, but to measure
how much of the total change one of them explains: stage length.

---

## 3. Data

### 3.1 Source

| | |
|---|---|
| Origin | `juwra.com` |
| Nature | Independent WRC archive, not affiliated with the FIA |
| Maintainer | Jonkka, since 1973 |
| Format | Static HTML pages, no API |
| Coverage | 1973 to 2026 |

Two reasons drove the choice. It is the most complete public source for the period,
and it publishes each event's surface as an explicit field
(`Surface: Gravel / Asphalt / Snow`), which removes the need for manual
classification.

### 3.2 Coverage

```
Events in calendars        682
Events collected           633   (93%)
Events passing QC          609
Years covered              1973–2026
Distinct events            168
Distinct rallies           46
Mean events per year       11.3
```

Coverage is uneven. In 1973, 10 of 13 calendar events were collected; in 2024, all
13. The gap comes from events that do not publish timed distance, without which
average speed cannot be computed.

### 3.3 Variables

Thirteen fields are stored per event, but only three enter the calculation:

| Variable | Use |
|---|---|
| `surface` | Grouping for the surface analysis |
| `stage_distance_km` | Numerator of average speed |
| `time_s` | Denominator of average speed |
| `entries`, `finishers` | Finish rate |
| `year`, `slug`, `event`, `url` | Traceability |
| `winner`, `car`, `stages`, `total_distance_km` | Context, not used in the model |

Average speed is timed distance over the winner's time, with no adjustment:

```
speed_kmh = stage_distance_km / (time_s / 3600)
```

### 3.4 One methodological decision: surfaces are not reclassified

The archive publishes a declared surface for each event. It is used as-is.

The alternative would have been manual classification, for instance detecting that
Monte Carlo mixes asphalt and snow. That was rejected because it places an
editorial judgement inside the result: a reader could argue about the
classification instead of the data. Mixed-surface events are excluded from the
surface analysis, and that is stated in the limitations.

---

## 4. Quality control

### 4.1 Discard criteria

Two physical rules, defined before looking at results:

| Rule | Accepted range | Discarded |
|---|---|---|
| Timed distance | 50 to 1,200 km | 19 |
| Resulting average speed | 40 to 160 km/h | 5 |
| Declared surface | Gravel, Asphalt, Snow | 0 |
| **Total** | | **24** |

### 4.2 The cases behind each rule

**Out-of-range distance (19 cases).** The upper bound exists for marathon events.
Côte d'Ivoire, between 1976 and 1985, ran editions of 4,000 to 5,622 timed
kilometres because the entire route counted as a stage, with no road sections.
These are real records, not extraction errors, but comparing their average with a
300 km rally measures something different. The four most extreme:

```
1979  Cote du Ivoire Rallye Bandama   5,622 km
1978  Rallye Bandama Cote d'Ivoire    5,472 km
1980  Rallye Cote d'Ivoire            5,226 km
1981  Rallye Cote d'Ivoire            5,087 km
```

**Out-of-range speed (5 cases).** An average below 40 km/h or above 160 km/h at
world championship level means the winner's time and the distance do not describe
the same route, almost always an extraction problem in the event page.

### 4.3 What was not done

No row was corrected by hand. When a record fails a filter it is discarded and the
discard is reported. Rewriting a value by hand would have made the dataset look
cleaner without being cleaner.

---

## 5. Results

### 5.1 The time series

| Period | Average speed | n |
|---|---:|---:|
| 1973–1979 | 81.2 km/h | 56 |
| 2020–2026 | 101.1 km/h | 85 |
| **Difference** | **+19.9 km/h** | |

In relative terms, 24.6% faster over half a century.

### 5.2 The stage-length confounder

Rallies shortened over the same period:

```
1973–1979   574 km of stages on average   (n=56)
2020–2026   298 km of stages on average   (n=85)
Reduction   48%
```

Length correlates negatively with average speed:

```
Pearson correlation (distance ↔ speed)   −0.368
```

More timed kilometres means lower average speed. The mechanism is
straightforward: long rallies include endurance stages with less technical, more
punishing routes, while short rallies concentrate fast stages.

**The control.** Restricting the sample to rallies of similar length, between 250
and 400 km of stages, the gain drops from +19.9 to **+16.5 km/h**.

**3.5 of the 19.9 km/h are explained by the shortening of routes**, not by car
development. That is 17% of the total change, not one third.

A regression controlling length differently, with year as the predictor and timed
kilometres as a covariate, gives 17.7 km/h. The two methods do not agree to the
decimal and should not: the first restricts the sample to a band where only 10
rallies from the 1970s remain, the second uses all 141 from both extremes. What
both support is that the calendar effect sits between 11% and 17% of the total
change.

By decade, with the control applied:

| Decade | Average speed | n |
|---|---:|---:|
| 1970s | 84.95 | 10 |
| 1980s | 99.38 | 3 |
| 1990s | 95.73 | 27 |
| 2000s | 94.92 | 125 |
| 2010s | 100.34 | 118 |
| 2020s | 101.42 | 79 |

Note the sample sizes in the 1970s and 1980s under this filter: 10 and 3. That
makes the 1980s value (99.38) unreliable, and explains why the series is not
monotonic.

### 5.3 Surfaces

| Decade | Asphalt | Snow | Gravel |
|---|---:|---:|---:|
| 1970s | 75.9 (n=30) | 78.6 (n=4) | 88.8 (n=22) |
| 1980s | 83.5 (n=40) | 100.9 (n=10) | 90.5 (n=50) |
| 1990s | 88.6 (n=39) | 106.6 (n=8) | 95.2 (n=61) |
| 2000s | 94.4 (n=37) | 110.1 (n=10) | 94.3 (n=83) |
| 2010s | 99.6 (n=41) | 108.5 (n=10) | 98.8 (n=79) |
| 2020s | 98.4 (n=28) | 119.9 (n=7) | 100.0 (n=50) |

Comparing extremes:

| Surface | 1973–1979 | 2020–2026 | Change |
|---|---:|---:|---:|
| Snow | 78.6 (n=4) | 119.9 (n=7) | +41.3 |
| Asphalt | 75.9 (n=30) | 98.4 (n=28) | +22.5 |
| Gravel | 88.8 (n=22) | 100.0 (n=50) | +11.2 |

Three observations:

**Snow went from slowest to fastest.** In the 1970s it was the slowest surface in
the championship; today it sits almost 20 km/h above asphalt. The sign is
consistent across every intermediate decade, but the sample is 4 and 7 events, so
the magnitude is imprecise.

**Asphalt stalled.** It is the only series that declines: 99.6 in the 2010s, 98.4
in the 2020s. The most likely explanation is the addition of mixed-surface Central
European events and the shortening of stages, but **that is not measured in this
analysis**.

**Gravel was already the fastest surface in 1973.** That is the point that
invalidates the 1981 contrast, explained in section 5.5.

### 5.4 Reliability

Finish rate, percentage of entries that complete the event:

| Period | Rate | n |
|---|---:|---:|
| 1973–1990 | 39.6% | 166 |
| 1991–2009 | 55.3% | 228 |
| 2010–2026 | 71.3% | 215 |

In the 1970s, six of ten cars did not finish. Today seven of ten do. It is the
largest change in the project and it has nothing to do with speed.

One explanation these data cannot test: restart rules, which allow a car to rejoin
the following day with a penalty and still be classified. If that accounts for part
of the rise, the mechanical reliability gain is smaller than the table suggests.
It is left as an open hypothesis.

### 5.5 The 1981 contrast: a negative result

**The design.** The Audi Quattro arrived in 1981 and brought four-wheel drive to
the championship. If 4WD helps more where the surface is loose, the speed jump
should be larger on gravel than on asphalt. Asphalt would act as a control group
for everything else that improved at the same time: tyres, power, chassis,
preparation.

**The measurement.** Difference in differences, with two six-year windows either
side of 1981:

```
                   before (1975-80)     after (1982-87)      Δ
asphalt            78.62 (n=27)         84.60 (n=24)         +5.97
                   se 1.47              se 0.90
gravel             89.06 (n=19)         92.21 (n=30)         +3.15
                   se 3.29              se 2.02

DiD = Δgravel − Δasphalt = −2.83 km/h
Standard error           =  4.22
t                        = −0.67
```

**The reading.** The estimated effect is **negative and statistically
indistinguishable from zero**. There is no evidence that 4WD produced a larger
jump on gravel than on asphalt.

**Why the design fails, not 4WD.** The data itself gives it away: in 1973, gravel
was already 13 km/h faster than asphalt. The two surfaces are not comparable to
begin with.

Classic asphalt events such as the Tour de Corse or Monte Carlo are slow, twisty
routes. Gravel events include Finland, among the fastest in the calendar. Using
surface as treatment and control mixes the 4WD effect with the difference in route
character between events.

**The decision.** The negative result stays in the report rather than searching for
a window of years that yields significance. Choosing the window after seeing the
data is the mechanism by which a finding gets manufactured.

---

## 6. Discussion

### 6.1 What the data support

The data support three claims with different levels of confidence.

**High confidence:** average winner speed increased between the 1970s and the
2020s, and a measurable part of that increase is explained by shorter routes. The
length control reduces the gain from 19.9 to 16.5 km/h on large samples (n=56 and
n=85).

**Medium confidence:** reliability increased substantially. Samples are large
(n=166, 228, 215) but the variable does not distinguish mechanical failure from
other causes of retirement.

**Low confidence:** snow became the fastest surface. The sign is consistent across
six decades, but with 4 and 7 observations at the extremes the magnitude is a very
imprecise estimate.

### 6.2 What they do not support

The analysis cannot attribute the change to any of its components. Chassis, tyres,
power, aerodynamics, regulations and preparation all changed simultaneously, and
the archive records none of those fields.

Nor can it separate car improvement from route improvement. The length control
reduces the problem, but length is only one dimension of route design: two 300 km
rallies can be entirely different in character.

### 6.3 The error this analysis tries to avoid

An analysis of these data could have concluded that the WRC improved 24.6% without
mentioning the shortening of routes. That would be a correct number and a false
conclusion: it would attribute to engineering a change that is 11% to 17%
attributable to rallies getting shorter.

The length control does not remove the comparability problem. It reduces it enough
that +16.5 km/h is defensible and +19.9 is not.

---

## 7. Limitations

**One data point per event.** The winner is recorded. There is no information on
car, tyre, weather conditions or the rest of the field. Everything stated is about
the winner, not about the sport in general.

**Average speed depends on route design.** A rally can be fast because its route is
fast. The length control reduces the problem but does not eliminate it.

**Calendar composition changed.** In 1973 there were events with 1,258 timed
kilometres such as Morocco; today the longest is under 400. Comparing averages
across eras compares different calendars, not just different cars.

**93% coverage.** 51 calendar events do not publish timed distance. The loss is not
random: it affects the 1970s more, which is precisely one extreme of the
comparison.

**Mixed-surface events are excluded.** Monte Carlo and events combining asphalt and
snow are dropped from the surface analysis, because their average mixes two
traction regimes.

**The snow sample is tiny.** 4 events in the 1970s and 7 in the 2020s. The sign of
the change is consistent; the magnitude is not precise.

**A possible regulatory effect on reliability exists.** Restart rules may inflate
finish rates in recent decades. It is not measured here and cannot be measured with
the archive's variables.

---

## 8. Reproducibility

```bash
git clone https://github.com/ApoloArgonaut/wrc-01-speed-since-1973
cd wrc-01-speed-since-1973

python -m venv .venv && .venv/bin/pip install -r requirements.txt

# Collection: ~15 minutes, idempotent
.venv/bin/python -m src.ingest --desde 1973 --hasta 2026

# Analysis and figures
.venv/bin/python run_analysis.py
```

Every figure in this report comes from `reports/resultados.json`, produced by
`run_analysis.py`. None is written by hand.

| File | Purpose |
|---|---|
| `src/ingest.py` | Collects the 633 events. Idempotent: safe to interrupt and resume |
| `src/metrics.py` | Speed, finish rate, 1981 contrast, length control |
| `src/charts.py` | The five figures |
| `run_analysis.py` | Full pipeline, writes the JSON |

**A note on access.** The source site requires a browser `User-Agent` to return
content; without one it responds with empty HTML. This is handled in the
collector.

---

## 9. References

Data source:

- Jonkka. *juwra.com — World Rally Championship archive, 1973–present.*
  https://www.juwra.com

Method:

- Difference in differences with two periods and two groups, standard estimator.
  The standard error is computed as the square root of the sum of the variances of
  each mean.

No peer-reviewed literature on this dataset is cited because none was found that
analyses it with this approach. Declaring that is preferable to filling the section
with generic sport and statistics citations that support nothing written here.

---

## Appendix A. Full tables

### A.1 Series by decade and surface

| Decade | Asphalt | Snow | Gravel |
|---|---:|---:|---:|
| 1970s | 75.9 (n=30) | 78.6 (n=4) | 88.8 (n=22) |
| 1980s | 83.5 (n=40) | 100.9 (n=10) | 90.5 (n=50) |
| 1990s | 88.6 (n=39) | 106.6 (n=8) | 95.2 (n=61) |
| 2000s | 94.4 (n=37) | 110.1 (n=10) | 94.3 (n=83) |
| 2010s | 99.6 (n=41) | 108.5 (n=10) | 98.8 (n=79) |
| 2020s | 98.4 (n=28) | 119.9 (n=7) | 100.0 (n=50) |

### A.2 Length control, by decade

Rallies with 250 to 400 km of stages only.

| Decade | Average speed | n |
|---|---:|---:|
| 1970s | 84.95 | 10 |
| 1980s | 99.38 | 3 |
| 1990s | 95.73 | 27 |
| 2000s | 94.92 | 125 |
| 2010s | 100.34 | 118 |
| 2020s | 101.42 | 79 |

### A.3 The 1981 contrast, in detail

| Group | Period | Mean | se | n |
|---|---|---:|---:|---:|
| Asphalt | 1975–1980 | 78.62 | 1.47 | 27 |
| Asphalt | 1982–1987 | 84.60 | 0.90 | 24 |
| Gravel | 1975–1980 | 89.06 | 3.29 | 19 |
| Gravel | 1982–1987 | 92.21 | 2.02 | 30 |

DiD = −2.83, se = 4.22, t = −0.67

---

## Appendix B. Glossary

**Stage.** A timed section of a rally. The sum of stages is the distance used in
the average speed calculation.

**Road section.** The untimed link between stages, driven within traffic law.

**Marathon event.** A multi-day rally covering thousands of kilometres where the
entire route could count as a stage. Côte d'Ivoire was the extreme case.

**Group B.** The 1982–1986 category with very few technical restrictions. Cancelled
after a series of fatal accidents.

**4WD / four-wheel drive.** Drive to all four wheels. Enters the championship with
the Audi Quattro in 1981.

**Difference in differences (DiD).** A method comparing the change in one group
against the change in a control group over the same period, to isolate the effect
of an intervention from other simultaneous changes.

**Pearson (r).** Linear correlation coefficient between −1 and 1. Zero indicates
no linear relationship.

**Standard error (se).** A measure of the precision of an estimated mean. A large
se means the sample does not allow a precise estimate.

**Statistically indistinguishable from zero.** The observed value falls within the
range expected by chance if there were no effect. It does not prove the effect is
zero, only that these data cannot establish that it exists.
