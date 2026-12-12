"""Canonical messages shared by the Python and C parity tests."""

from pathlib import Path

from tw_schema import SCHEMA_HASH, pb

FIXTURE_DIR = Path(__file__).resolve().parent.parent / "firmware/host_tests/fixtures"


def canonical_record() -> pb.Record:
    rec = pb.Record(
        node_id=3,
        boot_id=7,
        seq=42,
        node_ms=1_234_567_890_123,
        fw_ver=1,
        schema_hash=SCHEMA_HASH,
        cal_id=2,
    )
    rec.sensors.t1 = 4.5
    rec.sensors.rh1 = 55.25
    rec.sensors.t2 = 4.75
    rec.sensors.t2_fresh = True
    rec.sensors.t3 = 5.0
    rec.sensors.lux1 = 0.0
    rec.health.bus0_errors = 1
    rec.health.heap_free = 123_456
    rec.network.rssi_dbm = -71
    return rec


def canonical_command() -> pb.Command:
    return pb.Command(
        target=2,
        counter=9,
        shim=pb.ShimCommand(
            sensor=pb.SENSOR_T3_AHT30,
            mode=pb.SHIM_MODE_STUCK,
            delay_ms=30_000,
            duration_ms=120_000,
            magnitude=0.5,
        ),
    )


FIXTURES = {
    "record.bin": canonical_record,
    "command.bin": canonical_command,
}


def main() -> None:
    FIXTURE_DIR.mkdir(parents=True, exist_ok=True)
    for name, make in FIXTURES.items():
        (FIXTURE_DIR / name).write_bytes(make().SerializeToString())


if __name__ == "__main__":
    main()
