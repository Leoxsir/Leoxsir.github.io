#pragma once
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <cstring>

// Adapted from AudioService.cpp. Native byte order, signed 16-bit PCM.
inline void scalePcm16InPlace(std::uint8_t* data, std::size_t len, float gain) {
    if (!data || !std::isfinite(gain)) return;
    while (len >= 2) {
        std::int16_t sample;
        std::memcpy(&sample, data, 2);
        const float scaled = sample * gain;
        sample = scaled > 32767 ? 32767 : scaled < -32768 ? -32768
                            : static_cast<std::int16_t>(scaled);
        std::memcpy(data, &sample, 2);
        data += 2;
        len -= 2;
    }
}
