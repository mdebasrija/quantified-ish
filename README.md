# Quantified-ish

I wore a Galaxy Watch 4 for around two and a half years, starting January 2024.

When I got it, it was a cool piece of tech, and I wanted something to track my step count better than what the smartwatch I was wearing then was doing, and go for the occasional swims (Bengaluru faced a water crisis that year and that plan went belly up).

I didn't really want to 'optimise myself' or something. Wearing it became a habit.

Mostly because it was just there. I did occasionally track everything, but that 'occasionally' was always there.

Eventually, in June 2026, while fiddling with data from other wearables, I figured might as well look at what I've accumulated over the years. I exported everything.

Samsung told me:

> 151,473 items exported.

Items?

Rows?

Measurements?

I had no idea.

This repository is where I try to figure that out.

Along the way:

* I fight bizarre Samsung CSV exports (more on that soon, since I am writing this right after I fixed that bug).
* Learn SQL and SQLite properly.
* Build a small personal data warehouse.
* Make plots that occasionally surprise me.
* Document bugs, dead ends, and discoveries.

This is not a wellness project.

It's not really quantified self either.

It's just...

**Quantified-ish.**

---

## Repository structure

```text
data/raw/        # Samsung exports (ignored by git)

database/        # SQLite databases (ignored by git)

scripts/         # Import and cleaning scripts

sql/             # SQL transformations

docs/            # Stories, notes and discoveries
```

---

## First hiccup

The first column in the heart rate export is called:

```text
source
```

And it's empty.

I spent a while convinced my parser was broken.

It wasn't.

The export had simply left behind a ghost column.
