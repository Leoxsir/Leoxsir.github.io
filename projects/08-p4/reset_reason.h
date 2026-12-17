#pragma once
#include "esp_system.h"

static inline const char *reset_name(esp_reset_reason_t reason)
{
    switch (reason) {
    case ESP_RST_POWERON: return "POWERON / CHIP_PU reset may appear here";
    case ESP_RST_EXT: return "EXTERNAL";
    case ESP_RST_SW: return "SOFTWARE";
    case ESP_RST_PANIC: return "PANIC";
    case ESP_RST_INT_WDT: return "INTERNAL INTERRUPT WDT";
    case ESP_RST_TASK_WDT: return "INTERNAL TASK WDT";
    case ESP_RST_WDT: return "INTERNAL OTHER WDT";
    case ESP_RST_BROWNOUT: return "BROWNOUT";
    case ESP_RST_DEEPSLEEP: return "DEEP SLEEP";
    default: return "OTHER / UNKNOWN";
    }
}
