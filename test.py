import itertools as it
from pathlib import Path

exec(Path('contract.py').read_text().split('class ParityDock')[0].replace('from genlayer import *', ''))
count = 0
for n in range(1, 5):
    for rows in it.product(['00', '01', '10', '11'], repeat=n):
        outputs = [[sum(x*y for x,y in zip(src, map(int, row))) % 2 for row in rows]
                   for src in it.product([0, 1], repeat=2)]
        floor = min(sum(a != b for a,b in zip(x,y)) for x,y in it.combinations(outputs, 2))
        p = distance(2, rows)
        assert p['distance_floor'] == floor == p['distance_ceiling']
        w = p['witness']
        assert [i for i,v in enumerate(outputs[int(w['delta'], 2)]) if v] == w['erase']
        count += 1
assert distance(2, ['10','01','?'])['distance_ceiling'] == 2
for invalid in [['1'], ['02'], [], [True]]:
    try:
        normalize({'rows':invalid}, 2, 1)
    except ValueError:
        continue
    raise AssertionError(invalid)
print(count, 'layouts verified')
