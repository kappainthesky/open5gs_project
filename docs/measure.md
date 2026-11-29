# 量測步驟（負責人：高銘佑）

> 待補：每個階段（P0～P3）照著做的量測步驟、次數與檔名。
> 參考說明書 5.2：nflog + `scripts/pfcp_rtt.py`、`scripts/attach_bench.sh`、iperf3 + mpstat + pidstat。

| 量測 | 檔名 | 放在 |
|---|---|---|
| PFCP 往返延遲 | `pfcp_Px.csv` | `data/Px/` |
| UE 連線時間 | `attach.csv` | `data/Px/` |
| 吞吐量 | `iperf_ul_Px.txt`、`iperf_dl_Px.txt` | `data/Px/` |
| CPU | `cpu_Px.txt`（mpstat）、`upf_Px.txt`（pidstat） | `data/Px/` |
