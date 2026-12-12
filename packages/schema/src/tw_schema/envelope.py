import hashlib
import hmac

from tw_schema.gen import tinywarden_pb2 as pb

MsgType = pb.MsgType

MAC_LEN = 16
_DOMAIN = b"TW1"


class EnvelopeError(ValueError):
    pass


def _check_type(msg_type: int) -> None:
    # proto3 enums are open, so a decoded type can be any int32; the MAC encodes it
    # as one byte, and 0 is never a valid message type.
    if not 0 < msg_type <= 0xFF:
        raise EnvelopeError(f"type {msg_type} out of range")


def mac_input(msg_type: MsgType, body: bytes) -> bytes:
    return _DOMAIN + bytes([msg_type]) + body


def _mac(key: bytes, msg_type: MsgType, body: bytes) -> bytes:
    return hmac.new(key, mac_input(msg_type, body), hashlib.sha256).digest()[:MAC_LEN]


def seal(msg_type: MsgType, body: bytes, key: bytes) -> pb.Envelope:
    _check_type(msg_type)
    return pb.Envelope(type=msg_type, body=body, mac=_mac(key, msg_type, body))


def open_envelope(env: pb.Envelope, expected_type: MsgType, key: bytes) -> bytes:
    _check_type(env.type)
    if len(env.mac) != MAC_LEN:
        raise EnvelopeError(f"mac length {len(env.mac)}, expected {MAC_LEN}")
    if not hmac.compare_digest(env.mac, _mac(key, env.type, env.body)):
        raise EnvelopeError("mac mismatch")
    if env.type != expected_type:
        raise EnvelopeError(f"type {env.type}, expected {expected_type}")
    return env.body
