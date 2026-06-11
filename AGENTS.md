# AGENTS.md

本文件定义 `F:\B2_drivers` 项目的工作规则。所有后续 agent 或人工继续推进时，都应先读本文件。

## 项目目标

在宇树 B2 四足机器人上实现 ROS1 Noetic 二次开发工程：

- 先跑通上层传感器驱动，尤其是 MID360 和 RoboSense Airy 雷达。
- 后续接入 ZED 深度相机。
- 在传感器数据链路稳定之后，再考虑 TF、外参标定、SLAM、导航和巡检任务。
- B2 本体 SDK 和运动控制后置，避免腿足机器人失控、碰撞或损坏。

## 当前已确认基础事实

- 机器人：Unitree B2
- 工控机：RTX 4070
- ROS：ROS1 Noetic
- 网络：WiFi 局域网，先按局域网通信考虑
- 雷达：
  - Livox MID360
  - RoboSense Airy
- 相机：全部为 ZED 深度相机
- SDK：
  - 传感器 SDK/ROS 驱动优先
  - Unitree SDK2 后置

## 当前优先级

当前不先做 B2 SDK 和运动控制。第一阶段只做传感器数据链路：

1. 记录真实工控机环境、网卡、设备连接情况。
2. 跑通 MID360 官方驱动，看到稳定点云数据。
3. 跑通 RoboSense Airy 官方驱动，看到稳定点云数据。
4. 记录话题名、frame_id、频率、启动命令、配置文件和驱动 commit。
5. 后续再做 ZED。
6. 再后续才考虑 TF、外参标定、SLAM、导航、B2 本体 SDK。

## 关键判断

- 旧 `.docx` 交接文档是 GPT 生成的第一版规划，只作为背景参考，不作为当前阶段划分依据。
- `F:\legged_robot.zip` 是完整 ROS1 工程参考，适合学习工程组织，但不能直接照搬其中旧机器人协议、IP、端口、状态码。
- 当前阶段的验收标准是“传感器数据进入 ROS 并可观察”，不是“机器人能运动”。
- 传感器外参可以先占位，精确标定后置。

## 安全规则

- 当前阶段不运行 B2 SDK 运动示例。
- 当前阶段不发布 `/cmd_vel`。
- 当前阶段不让 B2 腿足运动。
- 后续运动测试必须有人拿遥控器准备接管。
- 后续运动控制默认速度必须低速限幅。
- 后续 `cmd_vel` 必须有超时停车。
- 后续急停必须优先于所有运动命令。
- 不把 SLAM/导航问题和本体驱动问题混在同一轮调试里。

## 传感器阶段验收规则

每个传感器跑通后至少记录：

- 官方仓库地址
- commit hash 或版本
- 编译命令
- 启动命令
- 配置文件路径
- 输出话题
- `frame_id`
- `rostopic hz` 结果
- `rostopic echo -n 1 <topic>/header` 结果
- RViz 是否能看到数据
- 遇到的问题和解决方法

## 文档更新规则

每次有实质推进后，必须更新至少一个进度文件：

- `docs/project/PROJECT_STATUS.md`：更新当前阶段、已完成、阻塞、下一步。
- `docs/project/progress_log.md`：追加一条带日期的进度日志。
- `docs/project/PROJECT_OVERVIEW.md`：仅当项目事实、架构判断、参考结论发生变化时更新。
- `docs/superpowers/plans/2026-06-03-b2-ws-engineering-roadmap.md`：仅当当前路线图本身需要调整时更新。
- `docs/superpowers/plans/2026-05-18-b2-ros1-driver-plan.md`：早期历史计划，通常不再改，除非明确需要修正历史说明。

每条进度日志应包含：

- 日期
- 做了什么
- 得到什么结论
- 修改了哪些文件
- 下一步做什么
- 是否存在风险或阻塞

## 文件职责

- `README.md`：新会话入口。
- `AGENTS.md`：项目规则和协作约束。
- `docs/project/PROJECT_STATUS.md`：当前状态快照。
- `docs/project/PROJECT_OVERVIEW.md`：项目背景、架构方向、参考工程结论。
- `docs/project/progress_log.md`：持续推进日志。
- `docs/project/network_inventory.md`：网络、网卡、设备 IP 记录。
- `docs/project/troubleshooting.md`：故障排查记录。
- `docs/project/reference_legged_robot_alignment.md`：`legged_robot.zip` 参考工程对齐记录。
- `docs/superpowers/plans/2026-06-03-b2-ws-engineering-roadmap.md`：当前工程化路线图。
- `docs/superpowers/plans/2026-05-18-b2-ros1-driver-plan.md`：早期完整实施计划，保留作历史基线。

## Python 环境

如果后续需要在 Windows 侧运行 Python 脚本，默认使用 conda 环境 `Codex`。不要安装到 base、系统 Python 或项目 `.venv`。如果 `Codex` 环境缺失，先询问用户。

## Windows → Ubuntu 跨设备同步规则

本项目的工程文件（launch、config、rviz、scripts 等）在 Windows 侧编辑，实际运行在 B2 工控机（Ubuntu + ROS1 Noetic）上。由于无法直接推送文件到工控机，**每次修改工程文件后，必须明确告知用户改了什么、改了哪里**，方便用户手动复制过去。

修改文件后必须输出以下信息：

- **修改了哪些文件**（绝对路径或相对于项目根目录的路径）
- **每个文件的具体改动**（增/删/改了什么内容，不是 diff 全文，而是关键变更描述）
- **建议用户复制到的目标路径**（如果与源路径不同）

示例格式：

```
## 本次修改（需同步到工控机）

| 文件 | 改动 |
|---|---|
| `b2_ws/src/b2_sensors/config/airy_config.yaml` | `driver` 段删除 `frame_id: airy_link`；`ros` 段新增 `ros_frame_id: airy_link` |

复制命令（在工控机上）：
# 替换整个文件
scp ...  # 或手动拷贝
```
