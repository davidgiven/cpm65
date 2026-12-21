from build.llvm import llvmclibrary

llvmclibrary(
    name="zmalloc",
    cflags=["-std=c23"],
    srcs=["./zmalloc.c"],
    hdrs={"zmalloc.h": "./zmalloc.h"},
    deps=["third_party/zmalloc/zmalloc.h"],
)
