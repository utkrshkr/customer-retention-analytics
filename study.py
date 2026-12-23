"""Fixed 90-day design. Earlier monthly snapshots are sensitivity checks."""
from datetime import date, timedelta

CUTOFF = date(2011, 9, 1)
WINDOWS = (30, 60, 90)

def boundaries(day):
    return [(day + timedelta(days=n)).isoformat() for n in (-90, -30, 0, 90)]
