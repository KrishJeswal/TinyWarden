import importlib.util
from pathlib import Path

ROOT = Path(__file__).parents[3]
_spec = importlib.util.spec_from_file_location("proto_fixtures", ROOT / "scripts/proto_fixtures.py")
assert _spec is not None and _spec.loader is not None
fixtures = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fixtures)


def test_committed_fixtures_match_python_encoding() -> None:
    for name, make in fixtures.FIXTURES.items():
        assert (fixtures.FIXTURE_DIR / name).read_bytes() == make().SerializeToString(), name


def test_record_fixture_decodes_with_presence() -> None:
    from tw_schema import pb

    rec = pb.Record.FromString((fixtures.FIXTURE_DIR / "record.bin").read_bytes())
    assert rec.sensors.HasField("lux1") and rec.sensors.lux1 == 0.0
    assert not rec.sensors.HasField("lux2")
    assert not rec.sensors.HasField("t1_bmp")


def test_truncation_never_yields_the_full_record_but_can_decode() -> None:
    from google.protobuf.message import DecodeError

    from tw_schema import pb

    data = (fixtures.FIXTURE_DIR / "record.bin").read_bytes()
    full = pb.Record.FromString(data)
    decoded_partials = 0
    for cut in range(1, len(data)):
        try:
            partial = pb.Record.FromString(data[:-cut])
        except DecodeError:
            continue
        decoded_partials += 1
        assert partial != full
    # Protobuf has no integrity check: some cuts decode as valid shorter records,
    # which is why the Envelope MAC must be verified before decoding.
    assert decoded_partials > 0


def test_minimal_record_has_no_submessages() -> None:
    from tw_schema import pb

    rec = pb.Record.FromString((fixtures.FIXTURE_DIR / "record_minimal.bin").read_bytes())
    assert not rec.HasField("sensors")
    assert not rec.HasField("health")
    assert not rec.HasField("network")


def test_envelope_fixture_wraps_the_record_fixture() -> None:
    from tw_schema import pb
    from tw_schema.envelope import open_envelope

    env = pb.Envelope.FromString((fixtures.FIXTURE_DIR / "envelope.bin").read_bytes())
    body = open_envelope(env, pb.MSG_TYPE_RECORD, fixtures.TEST_KEY)
    assert body == (fixtures.FIXTURE_DIR / "record.bin").read_bytes()
