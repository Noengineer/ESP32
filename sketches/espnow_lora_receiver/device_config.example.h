#pragma once
// Copy to device_config.h locally and enter the receiver MAC.
// All zeros intentionally disable transmission until configured.
#define ESP_NOW_RECEIVER_MAC {0x00,0x00,0x00,0x00,0x00,0x00}
// Set receiver-side LoRa command strings locally; empty values never actuate.
#define LORA_ACTION_1 ""
#define LORA_ACTION_2 ""
