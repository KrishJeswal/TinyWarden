cmake_minimum_required(VERSION 3.16)
project(tw_host_tests C)

set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)

set(COMPONENTS ${CMAKE_CURRENT_LIST_DIR}/../components)

# Set before any target so vendored nanopb and Unity build with the same warnings.
if(MSVC)
    add_compile_options(/W4 /WX)
    add_compile_definitions(_CRT_SECURE_NO_WARNINGS)
else()
    add_compile_options(-Wall -Wextra -Werror)
endif()

add_library(unity STATIC unity/unity.c)
target_include_directories(unity PUBLIC unity)

add_library(twproto STATIC
    ${COMPONENTS}/twproto/nanopb/pb_common.c
    ${COMPONENTS}/twproto/nanopb/pb_encode.c
    ${COMPONENTS}/twproto/nanopb/pb_decode.c
    ${COMPONENTS}/twproto/gen/tinywarden.pb.c
)
target_include_directories(twproto PUBLIC ${COMPONENTS}/twproto/nanopb ${COMPONENTS}/twproto/gen)

enable_testing()

function(tw_test name)
    add_executable(${name} ${name}.c)
    target_link_libraries(${name} PRIVATE unity ${ARGN})
    target_compile_definitions(${name} PRIVATE TW_FIXTURE_DIR="${CMAKE_CURRENT_LIST_DIR}/fixtures")
    add_test(NAME ${name} COMMAND ${name})
endfunction()

tw_test(test_proto_roundtrip twproto)

tw_test(test_proto_parity twproto)
