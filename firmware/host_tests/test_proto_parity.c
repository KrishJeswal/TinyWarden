#include <stdio.h>
#include <string.h>

#include "pb_decode.h"
#include "pb_encode.h"
#include "tinywarden.pb.h"
#include "tw_schema_hash.h"
#include "unity.h"

void setUp(void) {}
void tearDown(void) {}

static size_t read_fixture(const char *name, uint8_t *buf, size_t cap)
{
    char path[512];
    snprintf(path, sizeof path, "%s/%s", TW_FIXTURE_DIR, name);
    FILE *f = fopen(path, "rb");
    TEST_ASSERT_NOT_NULL_MESSAGE(f, path);
    size_t n = fread(buf, 1, cap, f);
    int overflow = fgetc(f) != EOF;
    fclose(f);
    TEST_ASSERT_FALSE_MESSAGE(overflow, "fixture larger than its buffer");
    return n;
}

static tinywarden_v1_Record canonical_record(void)
{
    tinywarden_v1_Record rec = tinywarden_v1_Record_init_zero;
    rec.node_id = 3;
    rec.boot_id = 7;
    rec.seq = 42;
    rec.node_ms = 1234567890123ULL;
    rec.fw_ver = 1;
    rec.schema_hash = TW_SCHEMA_HASH;
    rec.cal_id = 2;
    rec.has_sensors = true;
    rec.sensors.has_t1 = true;
    rec.sensors.t1 = 4.5f;
    rec.sensors.has_rh1 = true;
    rec.sensors.rh1 = 55.25f;
    rec.sensors.has_t2 = true;
    rec.sensors.t2 = 4.75f;
    rec.sensors.has_t2_fresh = true;
    rec.sensors.t2_fresh = true;
    rec.sensors.has_t3 = true;
    rec.sensors.t3 = 5.0f;
    rec.sensors.has_lux1 = true;
    rec.sensors.lux1 = 0.0f;
    rec.has_health = true;
    rec.health.bus0_errors = 1;
    rec.health.heap_free = 123456;
    rec.has_network = true;
    rec.network.rssi_dbm = -71;
    return rec;
}

static tinywarden_v1_Command canonical_command(void)
{
    tinywarden_v1_Command cmd = tinywarden_v1_Command_init_zero;
    cmd.target = 2;
    cmd.counter = 9;
    cmd.which_action = tinywarden_v1_Command_shim_tag;
    cmd.action.shim.sensor = tinywarden_v1_Sensor_SENSOR_T3_AHT30;
    cmd.action.shim.mode = tinywarden_v1_ShimMode_SHIM_MODE_STUCK;
    cmd.action.shim.delay_ms = 30000;
    cmd.action.shim.duration_ms = 120000;
    cmd.action.shim.magnitude = 0.5f;
    return cmd;
}

static tinywarden_v1_Record minimal_record(void)
{
    tinywarden_v1_Record rec = tinywarden_v1_Record_init_zero;
    rec.node_id = 1;
    rec.seq = 1;
    return rec;
}

static tinywarden_v1_Alert canonical_alert(void)
{
    tinywarden_v1_Alert a = tinywarden_v1_Alert_init_zero;
    a.node_id = 3;
    a.boot_id = 7;
    a.seq = 5;
    a.node_ms = 1234567890999ULL;
    a.kind = tinywarden_v1_AlertKind_ALERT_KIND_EXCURSION_WARM;
    a.state = tinywarden_v1_AlertState_ALERT_STATE_RAISED;
    a.cause = tinywarden_v1_Cause_CAUSE_REAL_WARM;
    a.confidence = 0.875f;
    a.excluded_sensors = 1u << tinywarden_v1_Sensor_SENSOR_T2_DHT22;
    a.model_version = 4;
    a.record_seq = 42;
    return a;
}

static tinywarden_v1_NodeEvent canonical_node_event(void)
{
    tinywarden_v1_NodeEvent e = tinywarden_v1_NodeEvent_init_zero;
    e.node_id = 3;
    e.boot_id = 7;
    e.node_ms = 1234567891000ULL;
    e.kind = tinywarden_v1_NodeEventKind_NODE_EVENT_KIND_SHIM_ONSET;
    e.command_counter = 9;
    e.detail = 2;
    e.seq = 11;
    return e;
}

static tinywarden_v1_Command ota_command(void)
{
    tinywarden_v1_Command cmd = tinywarden_v1_Command_init_zero;
    cmd.target = 4;
    cmd.counter = 10;
    cmd.which_action = tinywarden_v1_Command_ota_tag;
    strcpy(cmd.action.ota.url, "http://192.168.50.10:8000/bundles/4");
    cmd.action.ota.size = 98304;
    for (int i = 0; i < 32; i++) {
        cmd.action.ota.sha256[i] = (pb_byte_t)(0xA0 + i);
    }
    cmd.action.ota.bundle_version = 4;
    cmd.action.ota.schema_hash = TW_SCHEMA_HASH;
    return cmd;
}

static tinywarden_v1_Command calibrate_command(void)
{
    tinywarden_v1_Command cmd = tinywarden_v1_Command_init_zero;
    cmd.target = 5;
    cmd.counter = 11;
    cmd.which_action = tinywarden_v1_Command_calibrate_tag;
    cmd.action.calibrate.cal_id = 3;
    cmd.action.calibrate.sensors_count = 2;
    cmd.action.calibrate.sensors[0].sensor = tinywarden_v1_Sensor_SENSOR_T1_AHT20;
    cmd.action.calibrate.sensors[0].offset = -0.25f;
    cmd.action.calibrate.sensors[0].gain = 1.0f;
    cmd.action.calibrate.sensors[1].sensor = tinywarden_v1_Sensor_SENSOR_T3_AHT30;
    cmd.action.calibrate.sensors[1].offset = 0.125f;
    cmd.action.calibrate.sensors[1].gain = 0.9921875f;
    return cmd;
}

static void assert_encodes_to_fixture(const pb_msgdesc_t *fields, const void *msg, const char *name)
{
    uint8_t expected[tinywarden_v1_Envelope_size];
    size_t expected_len = read_fixture(name, expected, sizeof expected);
    uint8_t actual[tinywarden_v1_Envelope_size];
    pb_ostream_t out = pb_ostream_from_buffer(actual, sizeof actual);
    TEST_ASSERT_TRUE(pb_encode(&out, fields, msg));
    TEST_ASSERT_EQUAL_size_t(expected_len, out.bytes_written);
    TEST_ASSERT_EQUAL_MEMORY(expected, actual, expected_len);
}

static void test_c_record_encoding_matches_python_bytes(void)
{
    tinywarden_v1_Record rec = canonical_record();
    assert_encodes_to_fixture(tinywarden_v1_Record_fields, &rec, "record.bin");
}

static void test_c_command_encoding_matches_python_bytes(void)
{
    tinywarden_v1_Command cmd = canonical_command();
    assert_encodes_to_fixture(tinywarden_v1_Command_fields, &cmd, "command.bin");
}

static void test_python_record_decodes_with_presence(void)
{
    uint8_t buf[tinywarden_v1_Record_size];
    size_t len = read_fixture("record.bin", buf, sizeof buf);
    tinywarden_v1_Record rec = tinywarden_v1_Record_init_zero;
    pb_istream_t in = pb_istream_from_buffer(buf, len);
    TEST_ASSERT_TRUE(pb_decode(&in, tinywarden_v1_Record_fields, &rec));

    TEST_ASSERT_EQUAL_UINT64(TW_SCHEMA_HASH, rec.schema_hash);
    TEST_ASSERT_TRUE(rec.sensors.has_lux1);
    TEST_ASSERT_EQUAL_FLOAT(0.0f, rec.sensors.lux1);
    TEST_ASSERT_FALSE(rec.sensors.has_lux2);
    TEST_ASSERT_FALSE(rec.sensors.has_t1_bmp);
    TEST_ASSERT_TRUE(rec.sensors.t2_fresh);
    TEST_ASSERT_EQUAL_INT32(-71, rec.network.rssi_dbm);
}

static void test_python_command_decodes_oneof(void)
{
    uint8_t buf[tinywarden_v1_Command_size];
    size_t len = read_fixture("command.bin", buf, sizeof buf);
    tinywarden_v1_Command cmd = tinywarden_v1_Command_init_zero;
    pb_istream_t in = pb_istream_from_buffer(buf, len);
    TEST_ASSERT_TRUE(pb_decode(&in, tinywarden_v1_Command_fields, &cmd));
    TEST_ASSERT_EQUAL(tinywarden_v1_Command_shim_tag, cmd.which_action);
    TEST_ASSERT_EQUAL_UINT32(120000, cmd.action.shim.duration_ms);
}

static void test_c_encodings_match_python_bytes_for_every_message(void)
{
    tinywarden_v1_Record minimal = minimal_record();
    assert_encodes_to_fixture(tinywarden_v1_Record_fields, &minimal, "record_minimal.bin");
    tinywarden_v1_Alert alert = canonical_alert();
    assert_encodes_to_fixture(tinywarden_v1_Alert_fields, &alert, "alert.bin");
    tinywarden_v1_NodeEvent event = canonical_node_event();
    assert_encodes_to_fixture(tinywarden_v1_NodeEvent_fields, &event, "node_event.bin");
    tinywarden_v1_Command ota = ota_command();
    assert_encodes_to_fixture(tinywarden_v1_Command_fields, &ota, "command_ota.bin");
    tinywarden_v1_Command cal = calibrate_command();
    assert_encodes_to_fixture(tinywarden_v1_Command_fields, &cal, "command_calibrate.bin");
}

static void test_minimal_record_decodes_without_submessages(void)
{
    uint8_t buf[tinywarden_v1_Record_size];
    size_t len = read_fixture("record_minimal.bin", buf, sizeof buf);
    tinywarden_v1_Record rec = tinywarden_v1_Record_init_zero;
    pb_istream_t in = pb_istream_from_buffer(buf, len);
    TEST_ASSERT_TRUE(pb_decode(&in, tinywarden_v1_Record_fields, &rec));
    TEST_ASSERT_FALSE(rec.has_sensors);
    TEST_ASSERT_FALSE(rec.has_health);
    TEST_ASSERT_FALSE(rec.has_network);
}

static void test_envelope_decodes_type_mac_and_record_body(void)
{
    uint8_t env_buf[tinywarden_v1_Envelope_size];
    size_t env_len = read_fixture("envelope.bin", env_buf, sizeof env_buf);
    uint8_t rec_buf[tinywarden_v1_Record_size];
    size_t rec_len = read_fixture("record.bin", rec_buf, sizeof rec_buf);

    tinywarden_v1_Envelope env = tinywarden_v1_Envelope_init_zero;
    pb_istream_t in = pb_istream_from_buffer(env_buf, env_len);
    TEST_ASSERT_TRUE(pb_decode(&in, tinywarden_v1_Envelope_fields, &env));
    TEST_ASSERT_EQUAL(tinywarden_v1_MsgType_MSG_TYPE_RECORD, env.type);
    TEST_ASSERT_EQUAL_size_t(rec_len, env.body.size);
    TEST_ASSERT_EQUAL_MEMORY(rec_buf, env.body.bytes, rec_len);

    assert_encodes_to_fixture(tinywarden_v1_Envelope_fields, &env, "envelope.bin");
}

static void test_envelope_with_short_mac_fails_to_decode(void)
{
    const uint8_t wire[] = {0x0A, 0x02, 0x08, 0x01, 0x12, 0x08, 1, 2, 3, 4, 5, 6, 7, 8, 0x18, 0x01};
    tinywarden_v1_Envelope env = tinywarden_v1_Envelope_init_zero;
    pb_istream_t in = pb_istream_from_buffer(wire, sizeof wire);
    TEST_ASSERT_FALSE(pb_decode(&in, tinywarden_v1_Envelope_fields, &env));
}

/* nanopb fills a missing fixed-length MAC with zeros, so verification must always
 * run the HMAC compare; an all-zero MAC is never a sentinel. */
static void test_envelope_without_mac_decodes_as_zero_mac(void)
{
    const uint8_t wire[] = {0x0A, 0x02, 0x08, 0x01, 0x18, 0x01};
    tinywarden_v1_Envelope env = tinywarden_v1_Envelope_init_zero;
    memset(env.mac, 0xFF, sizeof env.mac);
    pb_istream_t in = pb_istream_from_buffer(wire, sizeof wire);
    TEST_ASSERT_TRUE(pb_decode(&in, tinywarden_v1_Envelope_fields, &env));
    const uint8_t zeros[16] = {0};
    TEST_ASSERT_EQUAL_MEMORY(zeros, env.mac, sizeof zeros);
}

static void test_ota_sha256_round_trips_all_32_bytes(void)
{
    uint8_t buf[tinywarden_v1_Command_size];
    size_t len = read_fixture("command_ota.bin", buf, sizeof buf);
    tinywarden_v1_Command cmd = tinywarden_v1_Command_init_zero;
    pb_istream_t in = pb_istream_from_buffer(buf, len);
    TEST_ASSERT_TRUE(pb_decode(&in, tinywarden_v1_Command_fields, &cmd));
    TEST_ASSERT_EQUAL(tinywarden_v1_Command_ota_tag, cmd.which_action);
    TEST_ASSERT_EQUAL_HEX8(0xA0, cmd.action.ota.sha256[0]);
    TEST_ASSERT_EQUAL_HEX8(0xBF, cmd.action.ota.sha256[31]);
    TEST_ASSERT_EQUAL_UINT64(TW_SCHEMA_HASH, cmd.action.ota.schema_hash);
}

static void test_truncation_never_yields_the_full_record_but_can_decode(void)
{
    uint8_t buf[tinywarden_v1_Record_size];
    size_t len = read_fixture("record.bin", buf, sizeof buf);
    int decoded_partials = 0;
    for (size_t cut = 1; cut < len; cut++) {
        tinywarden_v1_Record rec = tinywarden_v1_Record_init_zero;
        pb_istream_t in = pb_istream_from_buffer(buf, len - cut);
        if (!pb_decode(&in, tinywarden_v1_Record_fields, &rec)) {
            continue;
        }
        decoded_partials++;
        TEST_ASSERT_FALSE_MESSAGE(rec.has_network && rec.network.rssi_dbm == -71,
                                  "a truncated record decoded to the full message");
    }
    /* Protobuf has no integrity check, so only the Envelope MAC catches truncation. */
    TEST_ASSERT_GREATER_THAN_INT(0, decoded_partials);
}

int main(void)
{
    UNITY_BEGIN();
    RUN_TEST(test_c_record_encoding_matches_python_bytes);
    RUN_TEST(test_c_command_encoding_matches_python_bytes);
    RUN_TEST(test_python_record_decodes_with_presence);
    RUN_TEST(test_python_command_decodes_oneof);
    RUN_TEST(test_c_encodings_match_python_bytes_for_every_message);
    RUN_TEST(test_minimal_record_decodes_without_submessages);
    RUN_TEST(test_envelope_decodes_type_mac_and_record_body);
    RUN_TEST(test_envelope_with_short_mac_fails_to_decode);
    RUN_TEST(test_envelope_without_mac_decodes_as_zero_mac);
    RUN_TEST(test_ota_sha256_round_trips_all_32_bytes);
    RUN_TEST(test_truncation_never_yields_the_full_record_but_can_decode);
    return UNITY_END();
}
