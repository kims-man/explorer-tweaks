"""explorer_tweaks.ahk 를 단일 exe 로 만든다: py build.py

AutoHotkey v2 실행기(AutoHotkey64.exe) 사본에 스크립트를 리소스(RCDATA #1)로 넣는다.
"""
import ctypes
import shutil
import sys
from ctypes import wintypes
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNTIME = Path(sys.argv[1] if len(sys.argv) > 1 else r"C:\Program Files\AutoHotkey\v2\AutoHotkey64.exe")
out = HERE / "dist" / "explorer_tweaks.exe"
out.parent.mkdir(exist_ok=True)
shutil.copy2(RUNTIME, out)
data = (HERE / "explorer_tweaks.ahk").read_text("utf-8-sig").encode("utf-8")

k = ctypes.WinDLL("kernel32", use_last_error=True)
k.BeginUpdateResourceW.restype = wintypes.HANDLE
k.BeginUpdateResourceW.argtypes = [wintypes.LPCWSTR, wintypes.BOOL]
k.UpdateResourceW.argtypes = [wintypes.HANDLE, ctypes.c_void_p, ctypes.c_void_p, wintypes.WORD, ctypes.c_char_p, wintypes.DWORD]
k.EndUpdateResourceW.argtypes = [wintypes.HANDLE, wintypes.BOOL]
h = k.BeginUpdateResourceW(str(out), False)
if not h or not k.UpdateResourceW(h, 10, 1, 1033, data, len(data)) or not k.EndUpdateResourceW(h, False):
    raise SystemExit(f"리소스 쓰기 실패: {ctypes.get_last_error()}")
print(out, out.stat().st_size)
