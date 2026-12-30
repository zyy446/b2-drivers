# Contributing

Thanks for helping other Unitree B2 owners.

## Reporting a problem

Open an issue with:

- Sensor model and firmware/driver version
- ROS version and where it runs (B2 NUC, external PC, ...)
- The exact launch command and the relevant log lines
- `rostopic list` / `rostopic hz` output if topics are involved

## Pull requests

- One topic per PR; keep launch/config changes separate from docs.
- If you verified something on real hardware, say so in the PR and update
  `src/b2_sensors/docs/sensor_topics.md` with topic, frame, and rate.
- Do not commit build output (`build/`, `devel/`), recordings, or
  presentation files.
