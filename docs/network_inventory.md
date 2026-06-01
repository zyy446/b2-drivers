# Network Inventory

Last updated: 2026-05-29

This file records the known LAN addresses for the B2 sensor-driver stage.

| Device | IP | Notes |
| --- | --- | --- |
| AC | `192.168.110.100` | Separate subnet recorded from current machine setup. |
| RoboSense Airy | `192.168.123.101` | Radar data-link target. |
| Livox MID360 | `192.168.123.114` | Radar data-link target. |
| Unitree B2 | `192.168.123.161` | Robot body. Motion control remains postponed. |
| Warning/input light | `192.168.123.105` | Peripheral device. |
| NUC `enp3s0` | `192.168.123.231` | Current NoMachine entry IP. MID360 traffic was not observed here during latest debugging. DHCP address. |
| NUC `enp5s0` | `192.168.123.100` | Second wired interface on the same subnet. Latest debugging found MID360 sends packets to this address; use this as Livox host IP for now. |
| NUC old/unconfirmed | `192.168.123.222` | Previously recorded value; not present in latest `ip addr`, so do not use for current sensor config unless re-confirmed. |

Current assumption: radar traffic is tested on the `192.168.123.0/24` LAN first. Use the actual interface address that receives the sensor packets as each driver host IP. For the latest MID360 test, use `192.168.123.100` in Livox `host_net_info`; `192.168.123.231` remains the remote-login address.
