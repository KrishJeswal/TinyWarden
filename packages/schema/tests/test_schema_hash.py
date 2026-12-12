import re
from pathlib import Path

from google.protobuf import descriptor_pb2

from tw_schema import SCHEMA_HASH, pb, schema_hash
from tw_schema.hashing import current_descriptor_bytes, feature_spec_bytes

C_HEADER = Path(__file__).parents[3] / "firmware/components/twproto/gen/tw_schema_hash.h"


def test_generated_constant_matches_current_sources() -> None:
    assert schema_hash(current_descriptor_bytes(), feature_spec_bytes()) == SCHEMA_HASH


def test_c_header_carries_the_same_hash() -> None:
    match = re.search(r"#define TW_SCHEMA_HASH 0x([0-9a-f]{16})ULL", C_HEADER.read_text())
    assert match is not None
    assert int(match.group(1), 16) == SCHEMA_HASH


def test_hash_changes_when_a_field_is_added() -> None:
    fdp = descriptor_pb2.FileDescriptorProto.FromString(pb.DESCRIPTOR.serialized_pb)
    record = next(m for m in fdp.message_type if m.name == "Record")
    record.field.add(name="extra", number=99, type=descriptor_pb2.FieldDescriptorProto.TYPE_UINT32)
    mutated = fdp.SerializeToString(deterministic=True)
    assert schema_hash(mutated, feature_spec_bytes()) != SCHEMA_HASH


def test_hash_changes_when_feature_spec_changes() -> None:
    assert schema_hash(current_descriptor_bytes(), feature_spec_bytes() + b"#") != SCHEMA_HASH


def test_line_endings_do_not_change_the_hash() -> None:
    spec = feature_spec_bytes()
    assert schema_hash(current_descriptor_bytes(), spec.replace(b"\n", b"\r\n")) == SCHEMA_HASH


def test_hash_fits_in_fixed64() -> None:
    assert 0 <= SCHEMA_HASH < 2**64
