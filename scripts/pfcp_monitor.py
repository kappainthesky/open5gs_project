#!/usr/bin/env python3
# pfcp_monitor.py　用法：sudo python3 pfcp_monitor.py <介面> [刪除門檻]
#   例：sudo python3 pfcp_monitor.py ens37　　IPsec 下抓不到時改用 nflog:6（見下方）
import subprocess, sys, time, collections

IFACE = sys.argv[1] if len(sys.argv) > 1 else "ens37"
ALLOWED = {"192.168.56.10", "192.168.56.20"}       # SMF、UPF
NAMES = {1: "HB-Req", 2: "HB-Rsp", 5: "Assoc-Req", 6: "Assoc-Rsp",
         50: "Est-Req", 51: "Est-Rsp", 52: "Mod-Req", 53: "Mod-Rsp",
         54: "Del-Req", 55: "Del-Rsp", 56: "Rpt-Req", 57: "Rpt-Rsp"}
DEL_LIMIT = int(sys.argv[2]) if len(sys.argv) > 2 else 3   # 10 秒內超過幾次刪除就告警
WINDOW = 10

cap = [] if IFACE.startswith("nflog") else ["-f", "udp port 8805"]  # nflog 不支援 -f
cmd = ["tshark", "-l", "-i", IFACE] + cap + ["-Y", "pfcp",
       "-T", "fields", "-E", "separator=/t", "-e", "frame.time_epoch",
       "-e", "ip.src", "-e", "pfcp.msg_type", "-e", "pfcp.seid"]
proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)

counts, deletions, last = collections.Counter(), collections.deque(), time.time()
for line in proc.stdout:
    ts, src, mtype, seid = (line.rstrip("\n").split("\t") + ["", "", "", ""])[:4]
    if not mtype:
        continue
    ts, mtype = float(ts), int(mtype.split(",")[0])   # 同欄多值時 tshark 以逗號串接
    counts[NAMES.get(mtype, f"type{mtype}")] += 1
    if src not in ALLOWED:
        print(f"[ALERT] {time.strftime('%X')} 未授權來源 {src} 送出 {NAMES.get(mtype, mtype)}")
    if mtype == 54:
        deletions.append(ts)
        while deletions and ts - deletions[0] > WINDOW:
            deletions.popleft()
        if len(deletions) > DEL_LIMIT:
            print(f"[ALERT] {time.strftime('%X')} {WINDOW} 秒內 {len(deletions)} 次 Session Deletion")
    if time.time() - last >= 10:
        print(f"[STAT] {time.strftime('%X')} " + "  ".join(f"{k}={v}" for k, v in sorted(counts.items())))
        counts.clear(); last = time.time()