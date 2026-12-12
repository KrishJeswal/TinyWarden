from tw_schema import pb


def test_absent_sensor_fields_stay_absent_after_round_trip() -> None:
    record = pb.Record(node_id=3, boot_id=7, seq=42, node_ms=123_456)
    record.sensors.t1 = 4.5
    decoded = pb.Record.FromString(record.SerializeToString())
    assert decoded.sensors.HasField("t1")
    assert decoded.sensors.t1 == 4.5
    assert not decoded.sensors.HasField("t3")
    assert not decoded.sensors.HasField("lux1")


def test_envelope_carries_body_bytes_verbatim() -> None:
    body = pb.Record(node_id=1, seq=1).SerializeToString()
    env = pb.Envelope(body=body, mac=b"\x00" * 16)
    assert pb.Envelope.FromString(env.SerializeToString()).body == body


def test_command_oneof_selects_one_action() -> None:
    cmd = pb.Command(target=2, counter=9, shim=pb.ShimCommand(mode=pb.SHIM_MODE_STUCK))
    assert pb.Command.FromString(cmd.SerializeToString()).WhichOneof("action") == "shim"
