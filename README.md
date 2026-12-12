# TinyWarden

Hospital-refrigerator monitoring on ESP32 sensor nodes. Every warm or freeze excursion raises an alarm; each node also diagnoses whether an abnormal reading is a real temperature event, a faulty sensor or a network intrusion, and attaches that diagnosis to the alarm without ever gating it.

This repository holds all of TinyWarden's software. The hardware layout is documented at <https://ksj9605.github.io/tinywarden-hardware-layout/>.

## Layout

| Path | Contents |
|---|---|
| `proto/` | `tinywarden.proto`, the single schema source for records, alerts, events and commands |
| `firmware/` | ESP-IDF apps (`node`, `injector`), shared components, host C tests |
| `packages/` | Python uv workspace: `schema`, `hub`, `fakenode`, `ml`, `tools` |
| `apps/dashboard/` | React + Vite + TypeScript dashboard |
| `deploy/` | systemd units and broker config for the Pi hub |
| `sim/` | the original presentation simulator |
