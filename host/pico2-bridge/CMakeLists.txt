# SPDX-FileCopyrightText: 2026 Priyanshu Rout
# SPDX-License-Identifier: Apache-2.0
cmake_minimum_required(VERSION 3.13)
set(PICO_BOARD pico2 CACHE STRING "Board")
include($ENV{PICO_SDK_PATH}/external/pico_sdk_import.cmake)
project(triweave_bridge C CXX ASM)
pico_sdk_init()
add_executable(triweave_bridge main.c bridge.c i2c_part.c i2c_mem.c)
pico_generate_pio_header(triweave_bridge ${CMAKE_CURRENT_LIST_DIR}/triweave_spi.pio)
target_link_libraries(triweave_bridge pico_stdlib hardware_pio hardware_clocks
                      hardware_i2c pico_i2c_slave pico_multicore)
pico_enable_stdio_usb(triweave_bridge 1)
pico_enable_stdio_uart(triweave_bridge 0)
pico_add_extra_outputs(triweave_bridge)
