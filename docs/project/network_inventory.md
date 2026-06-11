# Network Inventory

Last updated: 2026-06-02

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

## Dual-NIC Routing Note

The B2 NUC currently has two physical NICs on the same subnet:

| NIC | IP | Current role |
| --- | --- | --- |
| `enp3s0` | `192.168.123.231` | Remote login / NoMachine path. |
| `enp5s0` | `192.168.123.100` | Radar physical link and sensor host IP. |

This is ambiguous for Linux routing because both interfaces advertise a route to `192.168.123.0/24`. The kernel does not choose a path based on which cable the sensor is physically connected to; it chooses the best matching route from the routing table, using prefix length, metric, and route insertion/order. With two equal `/24` routes, traffic to `192.168.123.114` or `192.168.123.101` can be sent through the wrong NIC unless a more specific route exists.

Use host-specific `/32` routes for the radars:

```bash
sudo ip route replace 192.168.123.114/32 dev enp5s0 src 192.168.123.100
sudo ip route replace 192.168.123.101/32 dev enp5s0 src 192.168.123.100
```

Verify:

```bash
ip route get 192.168.123.114
ip route get 192.168.123.101
```

Expected output should contain `dev enp5s0 src 192.168.123.100`.
