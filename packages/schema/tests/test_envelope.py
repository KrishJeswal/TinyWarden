import pytest

from tw_schema import pb
from tw_schema.envelope import MAC_LEN, EnvelopeError, mac_input, open_envelope, seal

KEY = bytes(range(32))


def _record_body() -> bytes:
    return pb.Record(node_id=1, boot_id=2, seq=3).SerializeToString()


def test_round_trip_returns_the_body() -> None:
    body = _record_body()
    env = seal(pb.MSG_TYPE_RECORD, body, KEY)
    assert len(env.mac) == MAC_LEN
    assert open_envelope(env, pb.MSG_TYPE_RECORD, KEY) == body


def test_mac_input_differs_per_message_type() -> None:
    body = _record_body()
    assert mac_input(pb.MSG_TYPE_RECORD, body) != mac_input(pb.MSG_TYPE_ALERT, body)


def test_envelope_replayed_as_another_type_is_rejected() -> None:
    env = seal(pb.MSG_TYPE_NODE_EVENT, pb.NodeEvent(node_id=1, seq=4).SerializeToString(), KEY)
    env.type = pb.MSG_TYPE_RECORD
    with pytest.raises(EnvelopeError, match="mac"):
        open_envelope(env, pb.MSG_TYPE_RECORD, KEY)


def test_envelope_of_unexpected_type_is_rejected() -> None:
    env = seal(pb.MSG_TYPE_ALERT, b"\x08\x01", KEY)
    with pytest.raises(EnvelopeError, match="type"):
        open_envelope(env, pb.MSG_TYPE_RECORD, KEY)


def test_truncated_body_is_rejected() -> None:
    env = seal(pb.MSG_TYPE_RECORD, _record_body(), KEY)
    env.body = env.body[:-1]
    with pytest.raises(EnvelopeError, match="mac"):
        open_envelope(env, pb.MSG_TYPE_RECORD, KEY)


def test_wrong_key_is_rejected() -> None:
    env = seal(pb.MSG_TYPE_RECORD, _record_body(), KEY)
    with pytest.raises(EnvelopeError, match="mac"):
        open_envelope(env, pb.MSG_TYPE_RECORD, bytes(32))


def test_short_mac_is_rejected() -> None:
    env = seal(pb.MSG_TYPE_RECORD, _record_body(), KEY)
    env.mac = env.mac[:8]
    with pytest.raises(EnvelopeError, match="mac length"):
        open_envelope(env, pb.MSG_TYPE_RECORD, KEY)


def test_every_signed_message_carries_a_replay_counter() -> None:
    assert "seq" in pb.Record.DESCRIPTOR.fields_by_name
    assert "seq" in pb.Alert.DESCRIPTOR.fields_by_name
    assert "seq" in pb.NodeEvent.DESCRIPTOR.fields_by_name
    assert "counter" in pb.Command.DESCRIPTOR.fields_by_name
