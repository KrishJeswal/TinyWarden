idf_component_register(
    SRCS
        "nanopb/pb_common.c"
        "nanopb/pb_encode.c"
        "nanopb/pb_decode.c"
        "gen/tinywarden.pb.c"
    INCLUDE_DIRS "nanopb" "gen"
)
