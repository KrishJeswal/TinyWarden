import hashlib
from importlib import resources

from google.protobuf import descriptor_pb2


def normalize_descriptor(serialized_file_descriptor: bytes) -> bytes:
    fdp = descriptor_pb2.FileDescriptorProto.FromString(serialized_file_descriptor)
    fdp.ClearField("source_code_info")
    return fdp.SerializeToString(deterministic=True)


def schema_hash(descriptor: bytes, feature_spec: bytes, nanopb_options: bytes) -> int:
    # CRLF is normalised so Windows checkouts produce the same hash. The nanopb
    # options are included because they set what the firmware can decode.
    parts = [
        normalize_descriptor(descriptor),
        feature_spec.replace(b"\r\n", b"\n"),
        nanopb_options.replace(b"\r\n", b"\n"),
    ]
    framed = b"".join(len(part).to_bytes(8, "big") + part for part in parts)
    digest = hashlib.sha256(framed).digest()
    return int.from_bytes(digest[:8], "big")


def current_descriptor_bytes() -> bytes:
    from tw_schema.gen import tinywarden_pb2

    return tinywarden_pb2.DESCRIPTOR.serialized_pb


def feature_spec_bytes() -> bytes:
    return resources.files("tw_schema").joinpath("feature_spec.yaml").read_bytes()
