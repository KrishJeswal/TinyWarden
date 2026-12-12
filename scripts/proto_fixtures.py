"""Canonical messages shared by the Python and C parity tests."""

from pathlib import Path

from tw_schema import SCHEMA_HASH, pb
from tw_schema.envelope import seal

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


TEST_KEY = bytes(range(32))
OTA_SHA256 = bytes(range(0xA0, 0xC0))


def minimal_record() -> pb.Record:
    return pb.Record(node_id=1, seq=1)


def canonical_envelope() -> pb.Envelope:
    return seal(pb.MSG_TYPE_RECORD, canonical_record().SerializeToString(), TEST_KEY)


def canonical_alert() -> pb.Alert:
    return pb.Alert(
        node_id=3,
        boot_id=7,
        seq=5,
        node_ms=1_234_567_890_999,
        kind=pb.ALERT_KIND_EXCURSION_WARM,
        state=pb.ALERT_STATE_RAISED,
        cause=pb.CAUSE_REAL_WARM,
        confidence=0.875,
        excluded_sensors=1 << pb.SENSOR_T2_DHT22,
        model_version=4,
        record_seq=42,
    )


def canonical_node_event() -> pb.NodeEvent:
    return pb.NodeEvent(
        node_id=3,
        boot_id=7,
        node_ms=1_234_567_891_000,
        kind=pb.NODE_EVENT_KIND_SHIM_ONSET,
        command_counter=9,
        detail=2,
        seq=11,
    )


def ota_command() -> pb.Command:
    return pb.Command(
        target=4,
        counter=10,
        ota=pb.OtaCommand(
            url="http://192.168.50.10:8000/bundles/4",
            size=98_304,
            sha256=OTA_SHA256,
            bundle_version=4,
            schema_hash=SCHEMA_HASH,
        ),
    )


def calibrate_command() -> pb.Command:
    return pb.Command(
        target=5,
        counter=11,
        calibrate=pb.CalibrateCommand(
            cal_id=3,
            sensors=[
                pb.SensorCalibration(sensor=pb.SENSOR_T1_AHT20, offset=-0.25, gain=1.0),
                pb.SensorCalibration(sensor=pb.SENSOR_T3_AHT30, offset=0.125, gain=0.9921875),
            ],
        ),
    )


FIXTURES = {
    "record.bin": canonical_record,
    "record_minimal.bin": minimal_record,
    "command.bin": canonical_command,
    "envelope.bin": canonical_envelope,
    "alert.bin": canonical_alert,
    "node_event.bin": canonical_node_event,
    "command_ota.bin": ota_command,
    "command_calibrate.bin": calibrate_command,
}


def main() -> None:
    FIXTURE_DIR.mkdir(parents=True, exist_ok=True)
    for stale in FIXTURE_DIR.glob("*.bin"):
        if stale.name not in FIXTURES:
            stale.unlink()
    for name, make in FIXTURES.items():
        (FIXTURE_DIR / name).write_bytes(make().SerializeToString())


if __name__ == "__main__":
    main()
