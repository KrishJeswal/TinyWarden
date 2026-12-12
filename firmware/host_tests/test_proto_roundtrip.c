#include <string.h>

#include "pb_decode.h"
#include "pb_encode.h"
#include "tinywarden.pb.h"
#include "unity.h"

void setUp(void) {}
void tearDown(void) {}

static size_t encode_record(const tinywarden_v1_Record *rec, uint8_t *buf, size_t cap)
{
    pb_ostream_t out = pb_ostream_from_buffer(buf, cap);
    TEST_ASSERT_TRUE(pb_encode(&out, tinywarden_v1_Record_fields, rec));
    return out.bytes_written;
}

static tinywarden_v1_Record decode_record(const uint8_t *buf, size_t len)
{
    tinywarden_v1_Record rec = tinywarden_v1_Record_init_zero;
    pb_istream_t in = pb_istream_from_buffer(buf, len);
    TEST_ASSERT_TRUE(pb_decode(&in, tinywarden_v1_Record_fields, &rec));
    return rec;
}

static void test_record_round_trip_keeps_values_and_absence(void)
{
    tinywarden_v1_Record rec = tinywarden_v1_Record_init_zero;
    rec.node_id = 3;
    rec.boot_id = 7;
    rec.seq = 42;
    rec.node_ms = 123456;
    rec.has_sensors = true;
    rec.sensors.has_t1 = true;
    rec.sensors.t1 = 4.5f;
    rec.has_network = true;
    rec.network.rssi_dbm = -71;

    uint8_t buf[tinywarden_v1_Record_size];
    tinywarden_v1_Record out = decode_record(buf, encode_record(&rec, buf, sizeof buf));

    TEST_ASSERT_EQUAL_UINT32(42, out.seq);
    TEST_ASSERT_EQUAL_UINT64(123456, out.node_ms);
    TEST_ASSERT_TRUE(out.sensors.has_t1);
    TEST_ASSERT_EQUAL_FLOAT(4.5f, out.sensors.t1);
    TEST_ASSERT_FALSE(out.sensors.has_t3);
    TEST_ASSERT_FALSE(out.sensors.has_lux1);
    TEST_ASSERT_FALSE(out.has_health);
    TEST_ASSERT_EQUAL_INT32(-71, out.network.rssi_dbm);
}

int main(void)
{
    UNITY_BEGIN();
    RUN_TEST(test_record_round_trip_keeps_values_and_absence);
    return UNITY_END();
}
