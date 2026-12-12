import re
from pathlib import Path

from google.protobuf import descriptor_pb2

from tw_schema import SCHEMA_HASH, pb, schema_hash
from tw_schema.hashing import current_descriptor_bytes, feature_spec_bytes

ROOT = Path(__file__).parents[3]
C_HEADER = ROOT / "firmware/components/twproto/gen/tw_schema_hash.h"
OPTIONS = (ROOT / "proto/tinywarden.options").read_bytes()


def _hash(descriptor: bytes, spec: bytes, options: bytes = OPTIONS) -> int:
    return schema_hash(descriptor, spec, options)


def test_generated_constant_matches_current_sources() -> None:
    assert _hash(current_descriptor_bytes(), feature_spec_bytes()) == SCHEMA_HASH


def test_c_header_carries_the_same_hash() -> None:
    match = re.search(r"#define TW_SCHEMA_HASH 0x([0-9a-f]{16})ULL", C_HEADER.read_text())
    assert match is not None
    assert int(match.group(1), 16) == SCHEMA_HASH


def test_hash_changes_when_a_field_is_added() -> None:
    fdp = descriptor_pb2.FileDescriptorProto.FromString(pb.DESCRIPTOR.serialized_pb)
    record = next(m for m in fdp.message_type if m.name == "Record")
    record.field.add(name="extra", number=99, type=descriptor_pb2.FieldDescriptorProto.TYPE_UINT32)
    mutated = fdp.SerializeToString(deterministic=True)
    assert _hash(mutated, feature_spec_bytes()) != SCHEMA_HASH


def test_hash_changes_when_feature_spec_changes() -> None:
    assert _hash(current_descriptor_bytes(), feature_spec_bytes() + b"#") != SCHEMA_HASH


def test_line_endings_do_not_change_the_hash() -> None:
    crlf_spec = feature_spec_bytes().replace(b"\n", b"\r\n")
    crlf_options = OPTIONS.replace(b"\n", b"\r\n")
    assert _hash(current_descriptor_bytes(), crlf_spec, crlf_options) == SCHEMA_HASH


def test_hash_changes_when_nanopb_options_change() -> None:
    changed = OPTIONS.replace(b"max_size:384", b"max_size:256")
    assert changed != OPTIONS
    assert _hash(current_descriptor_bytes(), feature_spec_bytes(), changed) != SCHEMA_HASH


def test_hash_inputs_cannot_be_reshuffled_across_part_boundaries() -> None:
    desc = current_descriptor_bytes()
    assert _hash(desc, b"a\x00b", b"c") != _hash(desc, b"a", b"b\x00c")


def test_hash_fits_in_fixed64() -> None:
    assert 0 <= SCHEMA_HASH < 2**64
