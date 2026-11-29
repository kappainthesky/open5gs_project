#!/bin/bash
# VM-CP：啟動 srsenb + srsue，等到 UE 拿到 IP 並設好預設路由。用法：bash ue_up.sh
# 停止：sudo pkill -INT srsue; sudo pkill -INT srsenb
set -e
sudo pkill -INT srsue 2>/dev/null || true; sudo pkill -INT srsenb 2>/dev/null || true; sleep 3
sudo pkill -9 srsue 2>/dev/null || true; sudo pkill -9 srsenb 2>/dev/null || true
sudo ip netns add ue1 2>/dev/null || true
sudo tmux -L ran kill-server 2>/dev/null || true
sudo tmux -L ran new -d -s enb "stdbuf -oL srsenb > /tmp/enb.log 2>&1"
for i in $(seq 30); do grep -aq 'NG connection successful' /tmp/enb.log 2>/dev/null && break; sleep 1; done
grep -aq 'NG connection successful' /tmp/enb.log || { echo "srsenb 沒連上 AMF，看 /tmp/enb.log"; exit 1; }
sudo tmux -L ran new -d -s ue "stdbuf -oL srsue > /tmp/ue.log 2>&1"
for i in $(seq 60); do grep -aq 'PDU Session Establishment successful' /tmp/ue.log 2>/dev/null && break; sleep 1; done
IP=$(grep -aoE 'IP: [0-9.]+' /tmp/ue.log | tail -1 | cut -d' ' -f2)
[ -n "$IP" ] || { echo "UE 沒拿到 IP，看 /tmp/ue.log"; exit 1; }
sudo ip netns exec ue1 ip route replace default via 10.45.0.1 dev tun_srsue
echo "UE IP = $IP；畫面：sudo tmux -L ran attach -t enb（或 -t ue），離開按 Ctrl-b d"
sudo ip netns exec ue1 ping -c3 -W2 8.8.8.8
