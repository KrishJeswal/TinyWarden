#include <inttypes.h>

#include "esp_app_desc.h"
#include "esp_log.h"
#include "tw_schema_hash.h"

static const char *TAG = "tw_injector";

void app_main(void)
{
    const esp_app_desc_t *desc = esp_app_get_description();
    ESP_LOGI(TAG, "fw %s schema_hash 0x%016" PRIx64, desc->version, (uint64_t)TW_SCHEMA_HASH);
}
