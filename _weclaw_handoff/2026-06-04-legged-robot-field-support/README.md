# WeClaw handoff - legacy legged robot field support

Created: 2026-06-04

This folder is a standalone handoff package for remote review through WeClaw. It stores the Codex response record, the specific document changes made during this session, and a short field-test reference for `legged_robot.zip`.

## Isolation boundary

This folder is intentionally stored at:

```text
F:\B2_drivers\_weclaw_handoff\2026-06-04-legged-robot-field-support\
```

It is outside `b2_ws/`, outside B2 runtime packages, and outside the formal `docs/project/` status documents. Treat it as a read-only remote-review archive. Do not copy files from this folder into the B2 driver workspace unless a later task explicitly says to do so.

## Read order

1. `conversation_record.md` - what the user asked and what Codex answered.
2. `change_summary.md` - files changed in this session and why.
3. `field_support_notes.md` - concise troubleshooting reference for field testing.

## Canonical project docs updated

- `F:\B2_drivers\docs\project\reference_legged_robot_alignment.md`
- `F:\B2_drivers\docs\project\progress_log.md`

## Boundary

The legacy `legged_robot.zip` project is a ROS1 organization and troubleshooting reference only. It should not be launched directly on the current B2 sensor-stage project, and its old robot UDP/IP/state-code driver must not be copied to Unitree B2.
