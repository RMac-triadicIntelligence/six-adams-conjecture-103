"""Offline count audit for the version 1 Genome Gazing entry at /103."""
import argparse
import csv
import gzip
import io
import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import accumulate, product
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
SEATS = ('Aster', 'Birch', 'Cedar', 'Dune', 'Elm', 'Flint')
ARMS = ('adams', 'ten_percent', 'uniform', 'neutral')
HISTORIES = ('clustered', 'mixed')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_csv(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def validate_roster(ids, records):
    keys = [r['eukprot_v3_id'] for r in records]
    require(len(ids) == len(set(ids)) == len(keys) == 44, 'Expected 44 unique IDs')
    require(set(keys) == set(ids), 'Accession mismatch or duplicate')
    require(all(r['n_markers'] == '255' and 0 <= float(r['complete_pct']) <= 100
                and '_' in r['raw_species_label'] for r in records), 'Invalid metadata')


def genus_counts(records):
    return Counter(r['raw_species_label'].split('_', 1)[0] for r in records)


def capacity(counts, n):
    return sum(sorted(counts.values(), reverse=True)[:n])


def min_labels(counts, n):
    if n == 0:
        return 0
    totals = accumulate(sorted(counts.values(), reverse=True))
    return next(i for i, total in enumerate(totals, 1) if total >= n)


def check_bounds(counts, excluded, q):
    """Independently enumerate subset sizes and label counts by dynamic programming."""
    ways = Counter({(0, 0): 1})
    # Track best coverage when exactly j eligible genus names are chosen.
    best = {0: 0}
    for name, size in counts.items():
        following = Counter()
        for (n, labels), total in ways.items():
            for k in range(size + 1):
                following[n+k, labels+int(k > 0)] += total * comb(size, k)
        ways = following
        if name not in excluded:
            for j, total in list(best.items()):
                best[j+1] = max(best.get(j+1, 0), total + size)
    for n in range(sum(counts.values()) + 1):
        relevant = {g: v for (t, g), v in ways.items() if t == n}
        require(sum(relevant.values()) == comb(sum(counts.values()), n), 'Subset count')
        require(min(relevant) == min_labels(counts, n), 'Minimum label count')
    eligible = {name: v for name, v in counts.items() if name not in excluded}
    require(best[q] == capacity(eligible, q), 'Screen capacity')
    return best[q]


def tables(pairs, singles, bridge):
    """Vary the four singleton cells freely, then recover the paired K count."""
    for a, b, c in product(range(singles + 1), repeat=3):
        d = singles - a - b - c
        k = bridge - a - b
        if d >= 0 and 0 <= k <= pairs:
            yield k, a, b, c, d


def check_traces(allowed):
    """Check every state against the exact set and count endpoint coverage."""
    paths = defaultdict(list)
    path = ROOT / 'workbench' / 'visited.csv.gz'
    with gzip.open(path, 'rt', encoding='utf-8', newline='') as f:
        reader = csv.reader(f)
        next(reader)
        for seat, suite, history, arm, step, *values in reader:
            state = tuple(map(int, values))
            key = (arm, int(suite), history, seat)
            require(state in allowed, f'Infeasible table at {key} step {step}')
            require(len(paths[key]) == int(step), f'Step order at {key}')
            paths[key].append(state)
    expected = set(product(ARMS, range(96), HISTORIES, SEATS))
    require(set(paths) == expected and all(len(p) == 33 for p in paths.values()),
            'Missing or unexpected paths')
    targets = {row[0] for row in allowed}
    endpoints = {min(targets), max(targets)}
    summary = [['arm', 'individual_hits', 'individual_runs', 'pooled_hits',
                'pooled_runs', 'first_pooled_tables', 'first_pooled_k_values']]
    for arm in ARMS:
        hits, pooled = 0, 0
        for i, history in product(range(96), HISTORIES):
            together = set()
            for seat in SEATS:
                states = paths[arm, i, history, seat]
                require(states[0] == (24, 2, 2, 2, 2), 'Unexpected start')
                hits += endpoints <= {s[0] for s in states}
                together.update(states)
            pooled += endpoints <= {s[0] for s in together}
            if (i, history) == (0, 'mixed'):
                first = len(together), len({s[0] for s in together})
        summary.append([arm, hits, 1152, pooled, 192, *first])
    return summary


def compute():
    fixed = json.loads((DATA / 'counts.json').read_text(encoding='utf-8'))
    p, s, b = (fixed[key] for key in ('both_SMCs', 'one_SMC', 'K_in_carriers'))
    q = fixed['screen_carrier_genera']
    require((p, s, b, q, fixed['neither_SMC'], fixed['K_in_controls']) ==
            (36, 8, 28, 7, 226, 1), 'Wrong input version')
    rows = read_csv(DATA / 'eukprot.csv')
    validate_roster((DATA / 'roster.txt').read_text().splitlines(), rows)
    labels = genus_counts(rows)
    excluded = {r['genus_label'] for r in read_csv(DATA / 'screen_exclusions.csv')}
    require(excluded == {'Albugo', 'Saprolegnia', 'Chrysochromulina'}, 'Taxon list changed')
    screen = check_bounds(labels, excluded, q)
    general = capacity(labels, q)
    states = sorted(tables(p, s, b))
    options = Counter(row[0] for row in states)
    low, high = max(0, b - s), min(p, b)
    require(sorted(options) == list(range(low, high + 1)), 'Overlap bounds')
    overlaps = [['k', 'K_with_one_SMC', 'min_labels', 'min_outside_any_7',
                 'min_outside_screen_7', 'pair_pct', 'single_pct', 'gap_pp', 'tables']]
    for k, multiplicity in sorted(options.items()):
        r1, r2 = Fraction(k, p), Fraction(b-k, s)
        require(multiplicity == (b-k+1)*(s-b+k+1), 'Table multiplicity')
        rates = [f'{float(x*100):.4f}' for x in (r1, r2, r1-r2)]
        overlaps.append([k, b-k, min_labels(labels, k), max(0, k-general),
                         max(0, k-screen), *rates, multiplicity])
    quality = [['BUSCO_min_pct', 'retained', 'min_trios', 'min_trio_labels']]
    for floor in (0, 50, 60, 70, 75, 80, 85, 90):
        keep = [r for r in rows if float(r['complete_pct']) >= floor]
        needed = max(0, low - (len(rows)-len(keep)))
        quality.append([floor, len(keep), needed, min_labels(genus_counts(keep), needed)])
    quality_loss = [['max_pairs_outside_K_roster', 'min_trios_on_roster',
                     'min_trio_labels', 'min_trios_outside_screen_7']]
    for m in range(low+1):
        needed = max(0, low-m)
        quality_loss.append([m, needed, min_labels(labels, needed), max(0, needed-screen)])
    return {
        'overlaps.csv': overlaps,
        'tables.csv': [['k_pair', 'k_7', 'k_8', 'no_k_7', 'no_k_8'], *states],
        'labels.csv': [['genus_label', 'records'], *sorted(labels.items(),
                                                         key=lambda z: (-z[1], z[0]))],
        'bounds.csv': [['group', 'minimum_rows', 'minimum_labels', 'min_outside_any_7',
                        'min_outside_screen_7'],
                       ['K among carriers', b, min_labels(labels, b), b-general, b-screen],
                       ['pair and K', low, min_labels(labels, low), low-general, low-screen]],
        'completeness.csv': quality,
        'alignment.csv': quality_loss,
        'workbench.csv': check_traces(set(states)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='regenerate the seven result CSVs')
    args = parser.parse_args()
    out = compute()
    for name, rows in out.items():
        stream = io.StringIO()
        csv.writer(stream, lineterminator='\n').writerows(rows)
        data = stream.getvalue().encode()
        path = ROOT / 'results' / name
        if args.write:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)
        else:
            require(path.read_bytes() == data, f'Result mismatch in {name}')
    print('44 accessions, 34 genus labels. 165 feasible tables. k ranges from 20 to 28.')
    print('With shared IDs, at least 20 triple calls span at least 10 labels.')
    print('Seven labels hold at most 17 rows, or 14 with aligned green-algal and plant genus labels.')
    print('The paired detection rate exceeds the singleton rate from k = 23.')
    print('Verified 147456 moves plus 4608 starts against the feasible tables.')
    print('Wrote 7 CSVs.' if args.write else 'PASS. All seven result CSVs match.')


if __name__ == '__main__':
    main()
