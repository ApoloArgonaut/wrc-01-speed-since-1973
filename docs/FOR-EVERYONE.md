# 50 Years of Speed in the WRC

## For anyone who would rather not read tables

This document explains what was done and what was found, without jargon. Anything
with an odd name gets explained where it appears. There is a glossary at the end
just in case.

---

## What this is about

The World Rally Championship has been running since 1973. A rally is not held on a
circuit but on real roads: mountain, gravel, snow, asphalt. And every rally is
timed, with official results.

That means there is an archive of more than fifty years of official results from
the same sport. Excellent material for a simple question: how much faster is a
rally today than half a century ago?

The quick answer is 24.6% faster. The interesting answer is that part of that
improvement has nothing to do with the cars.

---

## Why the quick answer is wrong

A 1973 rally covered, on average, 574 kilometres of timed roads. A 2026 rally
covers 298.

Rallies became almost half as long.

A long rally is slower than a short one, and not because of the car: long rallies
include endurance stages, less technical roads, more wear. Short rallies concentrate
the fast stuff. So comparing a 574 km rally against a 298 km one is comparing two
different things.

When I compare only rallies of similar size, between 250 and 400 kilometres, the
improvement drops from 19.9 to 16.5 km/h.

Those 3.4 km/h are the effect of shortening rallies, not of improving cars.

---

## What did change, and it is the biggest thing of all

There is one number that surprised me more than the speed.

**In the 1970s, six out of ten cars did not finish a rally.**

Today seven out of ten do.

```
1973–1990   39.6% finished
1991–2009   55.3% finished
2010–2026   71.3% finish
```

That is reliability engineering, and it has nothing to do with going fast. It is the
largest change in the whole project and it almost never gets mentioned, because
people talk about speed.

There is an honest doubt these data cannot settle: today, if a car retires, it can
come back the next day with a penalty and appears as having finished. Before, a
failure took you out for good. So part of this improvement may be regulations rather
than mechanics. I cannot separate the two with this information, and I say so
because it is honest to say so.

---

## Snow, which went from slow to very fast

In the 1970s, snow was the slowest surface in the championship: 78.6 km/h.

Today it is the fastest: 119.9 km/h.

```
Surface      1973-79        2020-26        change
Snow          78.6           119.9         +41.3
Asphalt       75.9            98.4         +22.5
Gravel        88.8           100.0         +11.2
```

The most reasonable explanation is that on snow the limitation was never the
engine. With little grip, what matters is studded tyres and traction. If those two
advanced more than power did, snow is where it shows most.

**But be careful with this:** there are 4 snow rallies in the 1970s and 7 now. With
so few, I know the direction of the change is real, but I cannot defend that it is
exactly 41 km/h. It could be 30, it could be 50.

---

## An experiment that went wrong, and why I publish it anyway

This is the part that was hardest to write, and the most useful one.

I wanted to prove that four-wheel drive changed rallying. The idea was sound: the
Audi Quattro arrived in 1981 and brought four-wheel drive. If that genuinely helps,
it should show up more where the ground is loose, that is on gravel, than on
asphalt where grip was already good.

Asphalt would be the comparison group: everything else that improved in that period
(tyres, engines, preparation) affected both surfaces equally. If gravel rose more
than asphalt, that would be the 4WD.

**The data do not support it.**

```
              before 1981   after 1981   difference
asphalt       78.62         84.60        +5.97
gravel        89.06         92.21        +3.15

Difference between the two differences: −2.83
```

Gravel rose less than asphalt. The effect comes out negative and sits inside the
margin of error, meaning one cannot claim it exists.

**So 4WD was useless?** No. What fails is my comparison, and the data gives it away:
in 1973, gravel was already 13 km/h faster than asphalt.

That happens because classic asphalt events, such as Monte Carlo or the Tour de
Corse, are slow roads with many corners. And gravel events include Finland, which is
about as fast as it gets. They are not comparable to begin with.

Using one surface as the experiment and the other as the control mixes the 4WD
effect with the difference in route character between events. And that way you
cannot separate anything.

**What I could have done and did not:** try different windows of years until one
produced a significant result. That is called p-hacking, and it is the most common
way to manufacture a finding that does not exist. I preferred to leave it written
that it did not work.

---

## How it was done

The data come from `juwra.com`, an independent championship archive maintained by
one person since 1973. It is not an official FIA site.

Of 682 events in the calendars, I obtained 633. The rest do not publish timed
distance, and without that there is no way to compute speed.

Of those 633, I discarded 24 using rules fixed before looking at results:

```
19  for impossible distance (under 50 km or over 1200)
 5  for impossible speed (under 40 km/h or over 160)
```

The impossible-distance ones are almost all Côte d'Ivoire, which in the 70s and 80s
ran editions of up to 5,622 timed kilometres because the whole route counted as a
stage. Real data, not errors, but comparing that against a 300 km rally measures
something different.

No datum was corrected by hand. When something does not add up, it gets discarded
and the count of discards gets reported.

---

## What I cannot claim

I find this more useful to state than to hide.

**I cannot say today's cars are better.** I measure the winner's average speed in a
rally, which is a different thing. A car can be better and the rally slower because
of the route.

**I cannot say which factor weighed most.** Chassis, tyres, engines, aerodynamics,
regulations: all changed at once and the archive records none of them. These data
cannot isolate them.

**I cannot compare eras cleanly.** The calendar changed. In 1973 there were rallies
with 1,258 km of stages; today the longest is under 400. I am comparing different
calendars, not just different cars.

**I only have one data point per event: the winner.** There is no information on
tyres, conditions or the rest of the field. Everything I say is about whoever won.

---

## Why this project is useful to me

Because the interesting result is not the big number. It is having found that the
big number was inflated, and having been able to prove it with the archive itself.

An analysis that only said "rallies are 24.6% faster" would be correct and
misleading at the same time. The useful part was discovering that 3.5 of those
19.9 km/h were the route, and having the data to support it.

And the second useful part was the experiment that failed. Publishing that 4WD
cannot be isolated with these data is worth more than a forced result, because
anyone who knows the subject would have asked exactly that.

---

## If you want to look inside

The code, the data and the figures are in the repository. The technical report has
the full detail: formulas, sample sizes, discard criteria and the per-decade tables.

```
REPORT.md     the technical document, with the whole method
README.md     the summary with the figures
data/         the 633 rallies
src/          the code that computes everything
```

This document you are reading is the front door. The technical report is what is
behind it.
