"""Offline checks. Python 3.9+, optional C++11 compiler and Lua 5.3+."""
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parent
report = root / '13-tq3506/report.py'
module = runpy.run_path(str(report))
rows = json.loads(subprocess.check_output(['python3', str(report)]))
assert len(rows) == len(module['CATALOG_MAP']) == 20
assert all(row['status'] == 'MANUAL' for row in rows)
assert module['bounded_int']('3', 1, 3) == 3
for bad in (True, 1.5, 4):
    try:
        module['bounded_int'](bad, 1, 3)
    except ValueError:
        continue
    raise AssertionError(bad)
print('Report checks passed')

if shutil.which('lua'):
    subprocess.run(['lua', 'test_crc.lua'], cwd=root / '12-tbox', check=True)
else:
    print('Skipped CRC: no Lua interpreter')

with tempfile.TemporaryDirectory() as directory:
    temp = Path(directory)
    # Host stub: test enum mapping only. No device or ESP-IDF needed.
    (temp / 'esp_system.h').write_text("""
typedef enum {ESP_RST_POWERON, ESP_RST_EXT, ESP_RST_SW, ESP_RST_PANIC,
ESP_RST_INT_WDT, ESP_RST_TASK_WDT, ESP_RST_WDT, ESP_RST_BROWNOUT,
ESP_RST_DEEPSLEEP, ESP_RST_UNKNOWN} esp_reset_reason_t;
""")
    source = temp / 'test.cpp'
    source.write_text("""
#include "08-p4/reset_reason.h"
#include "11-companion/pcm_gain.hpp"
#include <cassert>
int main() {
    assert(!std::strcmp(reset_name(ESP_RST_SW), "SOFTWARE"));
    assert(!std::strcmp(reset_name(ESP_RST_UNKNOWN), "OTHER / UNKNOWN"));
    std::int16_t samples[] = {20000, -20000, 1};
    std::uint8_t bytes[8] = {};
    bytes[7] = 7;
    std::memcpy(bytes + 1, samples, 6);
    scalePcm16InPlace(bytes + 1, 7, 2);
    std::memcpy(samples, bytes + 1, 6);
    assert(samples[0] == 32767 && samples[1] == -32768);
    assert(samples[2] == 2 && bytes[7] == 7);
}
""")
    if shutil.which('c++'):
        exe = temp / 'check'
        subprocess.run(['c++', '-std=c++11', '-I', str(root), '-I', directory,
                        str(source), '-o', str(exe)], check=True)
        subprocess.run([str(exe)], check=True)
        print('Reset labels and PCM checks passed')
    else:
        print('Skipped reset labels and PCM: no C++ compiler')
