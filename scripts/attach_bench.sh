#!/bin/bash
# attach_bench.sh　用法：./attach_bench.sh P2 20
label=$1; runs=${2:-20}
for i in $(seq 1 $runs); do
  sudo srsenb > /dev/null 2>&1 &
  sleep 4
  sudo timeout 60 srsue 2>&1 | ts '%.s' | awk -v L="$label" -v R="$i" '
    /Attaching UE/ {t0=$1}
    /PDU Session Establishment successful/ {
      printf "%s,%d,%.3f\n", L, R, $1-t0
      system("sudo pkill -INT srsue"); exit
    }' >> attach.csv
  sudo pkill -INT srsue; sudo pkill -INT srsenb; sleep 5
done