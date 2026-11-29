# 環境變更紀錄（改 VM 前先拍快照，改了什麼寫在這裡）

## 2026-11-30　P0（林祐陞）
- 從 Lab VM 的關機快照 `before-split` 完整複製出 Open5GS-CP、Open5GS-UPF，原 VM 不動。
- 兩台都是 ens33 = NAT、ens37 = LAN segment N4-net；VM-CP 4 vCPU / 6 GB，VM-UP 2 vCPU / 2 GB。
- VM-CP：hostname `cp`；n4net 192.168.56.10/24，路由 10.45.0.0/16 via 192.168.56.20；停用 open5gs-upfd；
  `smf.yaml`、`amf.yaml`、`enb.conf` 的改動見 `configs/vm-cp/*.diff`；`ip_nonlocal_bind=1`。
- VM-UP：hostname `upf`；n4net 192.168.56.20/24；只留 open5gs-upfd（停用其他 open5gs、mongod、dnsmasq）；
  `upf.yaml` 見 `configs/vm-up/upf.yaml.diff`；`ip_forward=1`；NAT 在 `/etc/nftables.d/upf-nat.nft`；開機進 multi-user。
- 兩台：`/etc/resolv.conf` → `/run/NetworkManager/no-stub-resolv.conf`（8.8.8.8 + DHCP 給的 DNS，換電腦也能用）；
  裝了 strongswan、tshark、iperf3、sysstat、moreutils。
- VM-OBS（Kali）：唯一一張網卡接 N4-net，192.168.56.30/24。
- P0 驗證通過：CP→UE、UE→10.45.0.1、UE→8.8.8.8 都通；pcap 三段（p0_assoc / p0_attach / p0_killpdu）已給葉力誠，摘要見 `docs/p0_pfcp.md`。
