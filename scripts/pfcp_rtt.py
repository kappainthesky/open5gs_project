#!/usr/bin/env python3
# pfcp_rtt.py　用法：python3 pfcp_rtt.py pfcp_P2.csv
import sys, csv, statistics
RSP2REQ = {2: 1, 6: 5, 51: 50, 53: 52, 55: 54, 57: 56}   # Response type → Request type
SMF, UPF = "192.168.56.10", "192.168.56.20"
pend, rtt = {}, {}
for row in csv.reader(open(sys.argv[1])):
    if len(row) < 4 or not row[1]:
        continue
    ts, t, seq, src = float(row[0]), int(row[1]), row[2], row[3]
    if t in RSP2REQ.values() and src == SMF:       # 只記 SMF 送出的 Request
        pend[(t, seq)] = ts
    elif t in RSP2REQ and src == UPF and (RSP2REQ[t], seq) in pend:  # UPF 回的 Response
        t0 = pend.pop((RSP2REQ[t], seq))
        rtt.setdefault(RSP2REQ[t], []).append((ts - t0) * 1000)
for req, v in sorted(rtt.items()):
    v.sort()
    print(f"type {req:>2}: n={len(v):3d}  mean={statistics.mean(v):.3f} ms  "
          f"p50={v[len(v)//2]:.3f}  p95={v[max(int(len(v)*0.95)-1, 0)]:.3f}")