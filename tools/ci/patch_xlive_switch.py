p = "client/src/punch.cpp"
t = open(p).read()
t = t.replace("#include <ifaddrs.h>", "#if !defined(__SWITCH__)\n#include <ifaddrs.h>\n#endif")
t = t.replace("    ifaddrs* list = nullptr;", "#if defined(__SWITCH__)\n    return;\n#else\n    ifaddrs* list = nullptr;")
t = t.replace("    ::freeifaddrs(list);", "    ::freeifaddrs(list);\n#endif")
open(p, "w").write(t)
