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
    fclose(f);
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

static void test_truncated_record_is_rejected(void)
{
    uint8_t buf[tinywarden_v1_Record_size];
    size_t len = read_fixture("record.bin", buf, sizeof buf);
    for (size_t cut = 1; cut < len; cut++) {
        tinywarden_v1_Record rec = tinywarden_v1_Record_init_zero;
        pb_istream_t in = pb_istream_from_buffer(buf, len - cut);
        bool ok = pb_decode(&in, tinywarden_v1_Record_fields, &rec);
        if (ok) {
            TEST_ASSERT_FALSE_MESSAGE(rec.has_network && rec.network.rssi_dbm == -71,
                                      "a truncated record decoded to the full message");
        }
    }
}

int main(void)
{
    UNITY_BEGIN();
    RUN_TEST(test_c_record_encoding_matches_python_bytes);
    RUN_TEST(test_c_command_encoding_matches_python_bytes);
    RUN_TEST(test_python_record_decodes_with_presence);
    RUN_TEST(test_python_command_decodes_oneof);
    RUN_TEST(test_truncated_record_is_rejected);
    return UNITY_END();
}
