# 故障排查记录 / Troubleshooting Log

记录 B2 项目传感器驱动调试过程中遇到的典型问题和解决方案。每个条目包含问题现象、根因、修复和验证结果，方便后续遇到类似问题时快速定位。

> **通用排查前置**：当任一雷达话题不发布时，优先检查 `ip route get <雷达IP>` 确认路由是否走对网口。双网卡同网段是本项目中 MID360 和 Airy 的共同坑点。

---

## [2026-06-01] MID360 ROS1 驱动不发布 /livox/lidar：双网卡同网段导致路由走错

### 一、问题现象

在 `~/b2_ws` 工作空间中启动 MID360：

```bash
source ./devel/setup.bash
roslaunch b2_sensors mid360_test.launch
```

启动后 `livox_ros_driver2` 可以正常初始化，日志中能看到：

```text
Livox Ros Driver2 Version: 1.2.6
Config file : /home/legged/b2_ws/src/b2_sensors/config/mid360_config.json
Init lds lidar successfully!
```

但 topic 检查失败：

```text
Topic did not appear within 15.0s: /livox/lidar
Topic did not appear within 15.0s: /livox/imu
Radar topic check failed.
```

之前还出现过：

```text
Handle detection data, dev_type:9, sn:47MDM4R0020537, cmd_port:56100
Query livox lidar Fw type failed, the status:-4
```

其中 `status:-4` 表示 SDK 命令通信超时，说明雷达发现包可能能收到，但命令通信/数据回传链路没有闭环。

### 二、根因分析

本机存在两个有线网口，且两个网口都处在 `192.168.123.0/24` 网段：

```text
enp3s0 = 192.168.123.231/24
enp5s0 = 192.168.123.100/24
```

MID360 实际连接在 `enp5s0` 上，雷达 IP 为：

```text
MID360 = 192.168.123.114
```

通过 ARP 表确认：

```bash
ip neigh show dev enp5s0
```

看到：

```text
192.168.123.114 lladdr e4:7a:2c:88:1e:37 STALE
```

但系统默认访问 `192.168.123.114` 时，路由走到了 `enp3s0`：

```bash
ip route get 192.168.123.114
```

异常时输出类似：

```text
192.168.123.114 dev enp3s0 src 192.168.123.231
```

这导致 Livox SDK 虽然能看到部分发现信息，但后续查询固件、启动点云流、IMU 回传等通信走错网口，最终 `/livox/lidar` 和 `/livox/imu` 不发布。

### 三、修复方法

**1. 确认 `mid360_config.json` 中 host_net_info 使用正确的网口 IP**

配置文件路径：`~/b2_ws/src/b2_sensors/config/mid360_config.json`

关键配置项（使用连接 MID360 的 `enp5s0` 的 IP `192.168.123.100`）：

```json
"host_net_info": {
  "cmd_data_ip": "192.168.123.100",
  "push_msg_ip": "192.168.123.100",
  "point_data_ip": "192.168.123.100",
  "imu_data_ip": "192.168.123.100"
},
"lidar_configs": [
  {
    "ip": "192.168.123.114"
  }
]
```

可用以下命令确认：

```bash
grep -n "cmd_data_ip\|push_msg_ip\|point_data_ip\|imu_data_ip\|\"ip\"" \
~/b2_ws/src/b2_sensors/config/mid360_config.json
```

**2. 添加精确主机路由，强制 MID360 的 IP 走 enp5s0**

```bash
sudo ip route replace 192.168.123.114/32 dev enp5s0 src 192.168.123.100
```

**3. 确认路由已经正确**

```bash
ip route get 192.168.123.114
```

正确输出应类似：

```text
192.168.123.114 dev enp5s0 src 192.168.123.100
```

### 四、验证结果

重新启动：

```bash
cd ~/b2_ws
source devel/setup.bash
roslaunch b2_sensors mid360_test.launch
```

验证 topic：

```bash
rostopic list | grep livox
```

修复后输出：

```text
/livox/imu
/livox/lidar
```

验证点云频率：

```bash
rostopic hz /livox/lidar
```

结果正常：

```text
average rate: 20.000
```

验证 IMU 频率：

```bash
rostopic hz /livox/imu
```

结果正常：

```text
average rate: 200.000
```

### 五、最终结论

本次问题不是 ROS launch 文件错误，也不是 livox_ros_driver2 编译问题，而是**双网卡同网段导致 Linux 路由选择错误**。

最终有效配置：

| 项目 | 值 |
|---|---|
| MID360 所在网口 | `enp5s0` |
| 主机 IP | `192.168.123.100` |
| MID360 IP | `192.168.123.114` |
| 强制路由 | `192.168.123.114/32 dev enp5s0 src 192.168.123.100` |
| 点云 topic | `/livox/lidar`，20 Hz |
| IMU topic | `/livox/imu`，200 Hz |

### 六、后续注意事项

当前通过 `ip route replace` 添加的是临时路由，**重启后可能失效**。后续如果再次出现 `/livox/lidar` 不发布，应优先检查：

```bash
ip route get 192.168.123.114
```

如果又变成走 `enp3s0`，需要重新执行：

```bash
sudo ip route replace 192.168.123.114/32 dev enp5s0 src 192.168.123.100
```

**长期建议：**

1. 避免两个物理网口使用同一个 `192.168.123.0/24` 网段；
2. 或者将 MID360 的 `/32` 主机路由写入 NetworkManager / netplan / 启动脚本中；
3. 保证 `mid360_config.json` 中的 `host_net_info` 始终填写连接 MID360 的主机网口 IP，而不是系统默认路由 IP。

---

## [2026-06-01] RoboSense Airy 驱动已启动但数据不走正确网口：同因双网卡路由

### 一、问题现象

Airy 物理连接在 `enp5s0` 上，配置和驱动正常启动后，检查路由：

```bash
ip route get 192.168.123.101
```

返回：

```text
192.168.123.101 dev enp3s0 src 192.168.123.231 uid 100 cache
```

说明系统将发往 Airy（`192.168.123.101`）的流量路由到了 `enp3s0` 而非实际连接的 `enp5s0`。

### 二、根因分析

与 MID360 问题（本文件第一条）完全相同的根因：

- 两个有线网口 `enp3s0` 和 `enp5s0` 均在 `192.168.123.0/24` 网段。
- Linux 内核在有多个同网段路由时，选择了先匹配的那条（`enp3s0`），导致 Airy 的数据通信无法到达正确的物理网口。

### 三、修复方法

添加精确主机路由，强制 Airy 流量走 `enp5s0`：

```bash
sudo ip route replace 192.168.123.101/32 dev enp5s0 src 192.168.123.100
```

确认路由已纠正：

```bash
ip route get 192.168.123.101
```

正确输出：

```text
192.168.123.101 dev enp5s0 src 192.168.123.100
```

### 四、验证结果

重新启动 Airy 驱动后，在 RViz 中订阅 `/b2/sensors/airy/points` 可以看到雷达点云数据。

### 五、最终结论

MID360 和 Airy 遇到了完全相同的网络路由问题，修复方式也一致——为每个雷达 IP 添加 `/32` 精确主机路由。当前 `192.168.123.0/24` 网段内所有雷达设备的路由汇总：

| 设备 | IP | 强制路由 |
|---|---|---|
| MID360 | `192.168.123.114` | `192.168.123.114/32 dev enp5s0 src 192.168.123.100` |
| Airy | `192.168.123.101` | `192.168.123.101/32 dev enp5s0 src 192.168.123.100` |

### 六、后续注意事项

同 MID360，这些路由均为临时配置，重启失效。两条路由需要一起持久化到 NetworkManager / netplan / 启动脚本。

---

## [2026-06-01] Airy frame_id 输出为默认值 `rslidar`：配置字段名错误

### 一、问题现象

`rostopic echo -n 1 /b2/sensors/airy/points/header` 输出：

```text
frame_id: "rslidar"
```

预期为 `airy_link`。

### 二、根因分析

`airy_config.yaml` 中将 `frame_id` 写在了 `driver` 段：

```yaml
# 错误写法——driver.frame_id 不被 SDK 读取
driver:
  frame_id: airy_link
```

但 `rslidar_sdk` 实际读取的是 `ros.ros_frame_id` 字段。正确写法：

```yaml
# 正确写法
ros:
  ros_frame_id: airy_link
```

由于配置放错位置，SDK 未读到自定义 frame_id，回退到了代码默认值 `rslidar`。

### 三、修复方法

`driver` 段删除 `frame_id: airy_link`；`ros` 段新增 `ros_frame_id: airy_link`。

### 四、验证结果

修复后：

```text
frame_id: "airy_link"
```

---

## [未解决] 前端大屏切网后机器人状态上传失败：legged_robot_2_ap → JXK_5G

### 一、问题现象

在 `legged_robot_2_ap` 网络下，前端大屏和四足机器人全部正常：
- 机器人状态可上传到前端大屏
- 前端大屏可正常显示机器人状态
- 前端可正常下发任务

切换到 `JXK_5G` 网络后，出现异常：
- 机器人状态上传失败
- 前端大屏无法看到机器人状态

### 二、已知环境信息

| 项目 | 值 |
|---|---|
| 前端大屏设备 WLAN IP | `172.16.204.3` |
| 机器人上设置的前端 IP | `172.16.204.3` |
| 正常网络 | `legged_robot_2_ap` |
| 异常网络 | `JXK_5G` |
| 两台设备 IP 在切网后是否变化 | 未确认 |

### 三、新发现（2026-06-09 补充）

关键补充信息：
1. 两网均使用 `172.16.204.x` 网段
2. **无论在哪个网络下，机器人都无法 ping 通前端**（即使 `legged_robot_2_ap` 下状态上传正常）

这说明存在两个独立问题，需分开排查。

### 四、问题 A：全部网络下 ping 不通前端（不影响上传）

这是前端大屏设备自身的防火墙问题。Windows 防火墙默认阻止入站 ICMP（ping），所以机器人 ping 不通是**正常的**，不影响业务通信。

结论：ping 不通不代表链路不通，需改用端口测试。

### 五、问题 B：JXK_5G 下状态上传失败（核心问题）

`legged_robot_2_ap` 通信正常，`JXK_5G` 通信异常，两个网络唯一的变量就是 WiFi AP 不同。最可能原因按优先级排列：

1. **AP 隔离（Client Isolation）**——`JXK_5G` 的路由器/AP 开启了客户端隔离，禁止同一 WiFi 下的设备互相通信。这是企业/公共 WiFi 的常见默认设置
2. **Windows 网络配置文件差异**——Windows 将 `legged_robot_2_ap` 识别为"专用网络"（允许入站），将 `JXK_5G` 识别为"公用网络"（防火墙更严格）
3. **VLAN/子网实际不互通**——虽然 IP 看起来在同一网段，但实际在隔离的二层域

### 六、优先排查项

- [x] ~~切网后 IP 是否变化~~ —— 用户确认 IP 正确，均为 172.16.204.x
- [x] ~~ping 测试~~ —— 已确认双向都 ping 不通，但这不是根因
- [ ] **核心：确认 `JXK_5G` 是否开启 AP 隔离**——查路由器管理后台，关掉 "AP 隔离" / "客户端隔离" / "Client Isolation" 选项
- [ ] 在前端大屏上切到 `JXK_5G` 后，检查 Windows 网络配置文件是否为"公用"——如果是，改为"专用网络"
- [ ] 用端口测试代替 ping：在机器人上跑 `nc -zv 172.16.204.3 <上传端口>` 验证端口可达性

### 七、排查命令

在机器人上（替代 ping，测试真实业务端口）：
```bash
# 假设状态上传用 TCP，端口需确认后替换
nc -zv 172.16.204.3 <端口号>
# 或者用 telnet
telnet 172.16.204.3 <端口号>
```

在前端大屏上检查 Windows 防火墙：
```bash
# PowerShell 查看当前网络配置文件
Get-NetConnectionProfile | Select Name, NetworkCategory
```

### 八、状态

**未解决**。下一步优先排查 `JXK_5G` 路由器的 AP 隔离设置和前端 Windows 网络配置文件类型。

---

### 九、环境约束（2026-06-09 补充）

`JXK_5G` 是国企单位内部网络，**不可随意更改路由器/AP 配置**。因此不能通过关闭 AP 隔离来解决。需要在不改动公司网络的前提下绕过该限制。

### 十、可行绕过方案

| 方案 | 操作 | 优缺点 |
|---|---|---|
| **方案一：自带便携路由器** | 带一个小路由器（如 TP-LINK 随身 Wi-Fi），创建本地 WiFi，机器人和前端大屏都连这个路由器。如需公网，路由器 WAN 口接公司网口 | 最稳定，完全不受公司网络限制；需额外设备 |
| **方案二：网线直连** | 机器人和前端大屏之间用一根网线直连，配置静态 IP（如 `172.16.205.x`），不走 WiFi | 零成本，最可靠；但设备物理距离受限 |
| **方案三：双网卡** | 机器人/前端同时连 `legged_robot_2_ap`（用于互通）和 `JXK_5G`（用于上外网），两网并存 | 需设备有两个网卡或 USB 网卡 |
| **方案四：前端双 WiFi** | 前端大屏用自带 AP 连机器人互通，同时用另一个网卡连公司网络 | 与方案三类似，只需前端侧操作 |

推荐**方案一**：几十块钱的便携路由器即可，创建一个独立局域网给机器人和前端专用，同时还能桥接公司网络出口。
