# pkgs/mod_a.py
print("__name__ =", __name__)
print("__package__ =", __package__)
from .mod_b import hello
hello()