# pkgs/mod_a.py
import sys

print("__name__ =", __name__)  # 两种方式都是 __main__，无法据此区分
print("__package__ =", __package__)  # -m 时为 "pkgs"，直接执行时为 None，决定相对导入能否解析
print("sys.path[0] =", sys.path[0])  # 路径顶层：-m 为 cwd（current working directory，当前工作目录），直接执行为脚本所在目录

from pkgs.mod_b import hello
hello()