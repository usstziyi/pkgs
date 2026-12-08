# pkgs/mod_c.py
import sys

print("__name__ =", __name__)  # -m 时为 "__main__"，被 import 时为 "pkgs.mod_c"
print("__package__ =", __package__)  # -m 时为 "pkgs"，直接执行时为 None，决定相对导入能否解析
print("sys.path[0] =", sys.path[0])  # 路径顶层：-m 为 cwd（current working directory，当前工作目录），直接执行为脚本所在目录

def greet() -> None:
    print("mod_c.greet() 被调用")
