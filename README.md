# 宇树 B2 二次开发项目工作入口

这个文件夹用于在不同设备、不同 agent、不同工作会话之间交接宇树 B2 二次开发项目的规则、进度和实施计划。

新设备或新会话开始时，按以下顺序阅读：

1. `AGENTS.md`：本项目工作规则和进度更新要求。
2. `docs/project/PROJECT_STATUS.md`：当前项目状态、已确认事实、下一步。
3. `docs/project/PROJECT_OVERVIEW.md`：项目总览、参考工程阅读结论、架构方向。
4. `docs/project/progress_log.md`：按时间记录的推进日志。
5. `docs/superpowers/plans/2026-06-03-b2-ws-engineering-roadmap.md`：当前 `b2_ws` 工程化路线图，后续优先按此推进。
6. `docs/superpowers/plans/2026-05-18-b2-ros1-driver-plan.md`：早期完整实施计划，保留作历史基线，按最新路线图选择性参考。

项目级 Markdown 文档统一集中在 `docs/project/`。根目录只保留 `README.md` 和 `AGENTS.md` 作为入口与协作规则，避免根目录继续堆积状态文件。

## 当前项目方向

目标是在宇树 B2 四足机器人上做 ROS1 Noetic 二次开发。当前优先做上层传感器驱动和数据链路验证，不先做 B2 本体 SDK 或运动控制。

当前已完成雷达数据链路验证，正在继续做 ZED 单相机角色和话题验证。后续工程结构先按 `2026-06-03-b2-ws-engineering-roadmap.md` 推进，不一次性重构已有可运行入口。

当前传感器阶段：

1. MID360 官方驱动已跑通，点云和 IMU 已验证。
2. RoboSense Airy 官方驱动已跑通，点云已验证。
3. ZED 继续逐台确认序列号、物理角色、话题、频率和可视化。
4. 雷达路由仍需持久化或脚本化，避免 B2 NUC 重启后失效。
5. 后续再做 TF、外参、SLAM、导航、Unitree SDK2 和运动控制。

当前不做：

- 不运行 B2 SDK 运动示例。
- 不发布 `/cmd_vel`。
- 不让 B2 腿足运动。
- 不做 SLAM、导航、外参精标定。

## 当前最重要的下一步

在真实 B2 工控机上：

1. 按已确认的后置摄像头序列号 `32046726` 跑 `zed_rear_test.launch`。
2. 逐台确认真正的 `zed_front_up` 和 `zed_front_down` 序列号。
3. 每确认一台 ZED，就更新对应 `zed_*.yaml`、`zed_*.launch` 和 `b2_sensors/docs/sensor_topics.md`。
4. 如果雷达路由在重启后丢失，先按路线图 Stage 2 做 `b2_tools` 路由检查/应用脚本。
