#!/usr/bin/env python3
"""Net once over the whole test from the gross legs of every period.

Usage: net_whole.py LEGS_DIR OUT_DIR
Reads legs/<hour>/shard-*/payout-<p>.tsv (gross legs: consumer owes provider),
pairs-<p>.tsv, positions-<p>.tsv, bill-<p>.tsv. Writes TSV only.
"""
import os, sys, glob, collections
legs, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
def rows(p):
    with open(p) as f:
        h = f.readline().rstrip('\n').split('\t')
        for line in f:
            yield dict(zip(h, line.rstrip('\n').split('\t')))
gross = collections.Counter()          # (debtor, creditor) -> amount, whole test
gross_p = collections.defaultdict(collections.Counter)
pairs_p = collections.defaultdict(collections.Counter)
pos_sum = collections.Counter()        # signed positions summed over parts and periods
pos_p = collections.defaultdict(collections.Counter)
bill = collections.Counter(); bill_q = collections.Counter(); bill_u = collections.Counter()
bill_pieces = collections.defaultdict(set)
legs_n = 0
hours = sorted(d for d in os.listdir(legs) if os.path.isdir(os.path.join(legs, d)))
for h in hours:
    per = h.rsplit('p', 1)[1]
    for sh in sorted(glob.glob(os.path.join(legs, h, 'shard-*'))):
        s = os.path.basename(sh)
        for r in rows(os.path.join(sh, f'payout-{per}.tsv')):
            a = int(r['amount']); legs_n += 1
            gross[(r['consumer'], r['provider'])] += a
            gross_p[per][(r['consumer'], r['provider'])] += a
        for r in rows(os.path.join(sh, f'pairs-{per}.tsv')):
            pairs_p[per][(r['debtor'], r['creditor'])] += int(r['amount'])
        for r in rows(os.path.join(sh, f'positions-{per}.tsv')):
            v = int(r['position'])
            if v: pos_sum[r['party']] += v; pos_p[per][r['party']] += v
        for r in rows(os.path.join(sh, f'bill-{per}.tsv')):
            k = (r['consumer'], r['offer'], r['meter'], r['price_per_unit'])
            bill[k] += int(r['amount']); bill_q[k] += int(r['quantity']); bill_u[k] += int(r['uses'])
            bill_pieces[r['consumer']].add(s)
def positions(g):
    p = collections.Counter()
    for (d, c), a in g.items():
        p[d] -= a; p[c] += a
    return p
def bilateral(g):
    b = {}
    for (d, c), a in g.items():
        k = (min(d, c), max(d, c)); b[k] = b.get(k, 0) + (a if d == k[0] else -a)
    return {k: v for k, v in b.items() if v}
G = sum(gross.values())
pos = positions(gross)
bil = bilateral(gross)
B = sum(abs(v) for v in bil.values())
M = sum(v for v in pos.values() if v > 0)
# sign of the book's positions: try both
# the books carry each party's position forward: the last period's positions are the whole test
pos_sum = pos_p[sorted(pos_p)[-1]]
same = all(pos.get(k, 0) == v for k, v in pos_sum.items()) and all(pos_sum.get(k, 0) == v for k, v in pos.items() if v)
flip = all(pos.get(k, 0) == -v for k, v in pos_sum.items()) and all(pos_sum.get(k, 0) == -v for k, v in pos.items() if v)
diff = [(k, pos.get(k, 0), pos_sum.get(k, 0)) for k in set(pos) | set(pos_sum)
        if pos.get(k, 0) not in (pos_sum.get(k, 0), -pos_sum.get(k, 0))]
with open(os.path.join(out, 'whole-test-gross-pairs.tsv'), 'w') as f:
    f.write('debtor\tcreditor\tgross_amount\n')
    for (d, c), a in sorted(gross.items(), key=lambda x: -x[1]): f.write(f'{d}\t{c}\t{a}\n')
with open(os.path.join(out, 'whole-test-net-pairs.tsv'), 'w') as f:
    f.write('debtor\tcreditor\tnet_amount\n')
    for (a, b), v in sorted(bil.items(), key=lambda x: -abs(x[1])):
        f.write(f'{a}\t{b}\t{v}\n' if v > 0 else f'{b}\t{a}\t{-v}\n')
with open(os.path.join(out, 'whole-test-net-positions.tsv'), 'w') as f:
    f.write('party\tnet_position_from_gross_legs\tsigned_position_in_the_books_at_the_last_closing\n')
    for k in sorted(set(pos) | set(pos_sum), key=lambda k: -abs(pos.get(k, 0))):
        if pos.get(k, 0) or pos_sum.get(k, 0): f.write(f'{k}\t{pos.get(k,0)}\t{pos_sum.get(k,0)}\n')
with open(os.path.join(out, 'whole-test-bills.tsv'), 'w') as f:
    f.write('consumer\toffer\tmeter\tquantity\tprice_per_unit\tamount\tuses\n')
    for k in sorted(bill): f.write(f'{k[0]}\t{k[1]}\t{k[2]}\t{bill_q[k]}\t{k[3]}\t{bill[k]}\t{bill_u[k]}\n')
with open(os.path.join(out, 'netting-summary.tsv'), 'w') as f:
    w = lambda k, v: f.write(f'{k}\t{v}\n')
    w('periods', len(hours)); w('gross_legs_read', legs_n)
    w('debtor_creditor_pairs_gross', len(gross)); w('gross_amount', G)
    w('pairs_after_bilateral_netting', len(bil)); w('bilateral_net_amount', B)
    w('parties_with_a_position', sum(1 for v in pos.values() if v)); w('multilateral_net_amount', M)
    w('bilateral_share_of_gross', f'{B/G:.6f}' if G else ''); w('multilateral_share_of_gross', f'{M/G:.6f}' if G else '')
    w('sum_of_net_positions', sum(pos.values()))
    w('positions_reconcile_with_books', 'yes same sign' if same else 'yes opposite sign' if flip else f'NO {len(diff)} parties differ')
    w('bill_total', sum(bill.values())); w('bill_lines_joined', len(bill))
    w('buyers_with_bill_in_more_than_one_piece', sum(1 for v in bill_pieces.values() if len(v) > 1))
    cum = collections.Counter()
    for per in sorted(gross_p):
        g = gross_p[per]; pp = positions(g); bb = bilateral(g)
        cum.update(g); cp = positions(cum)
        pm = all(cp.get(k, 0) == v for k, v in pos_p[per].items()) and all(pos_p[per].get(k, 0) == v for k, v in cp.items() if v)
        w(f'period_{per}', f'legs_gross={sum(g.values())} bilateral={sum(abs(v) for v in bb.values())} multilateral={sum(v for v in pp.values() if v>0)} pairs_file_total={sum(pairs_p[per].values())} carried_positions_match={"yes" if pm else "NO"}')
    for d in diff[:20]: w('DIFF', d)
print(open(os.path.join(out, 'netting-summary.tsv')).read())
