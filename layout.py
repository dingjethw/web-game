# Move/resize windows by process-id. Usage:
#   python layout.py <pid_substring_in_cmdline> <x> <y> <w> <h>
# Matches top-level windows whose owning process cmdline contains the substring.
import ctypes, sys
from ctypes import wintypes

user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32
try:
    user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))  # PER_MONITOR_AWARE_V2
except Exception:
    pass

needle, x, y, w, h = sys.argv[1], *map(int, sys.argv[2:6])

def pid_cmdline(pid):
    try:
        h_proc = kernel32.OpenProcess(0x1000, False, pid)  # QUERY_LIMITED_INFORMATION
        if not h_proc:
            return ''
        size = wintypes.DWORD(4096)
        buf = ctypes.create_unicode_buffer(4096)
        ok = kernel32.QueryFullProcessImageNameW(h_proc, 0, buf, ctypes.byref(size))
        kernel32.CloseHandle(h_proc)
        return buf.value if ok else ''
    except Exception:
        return ''

# We cannot read full cmdline via QueryFullProcessImageName (image path only),
# so match on window title instead when needle starts with 'title:'.
found = []
EnumProc = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

@EnumProc
def cb(hwnd, _):
    if not user32.IsWindowVisible(hwnd):
        return True
    length = user32.GetWindowTextLengthW(hwnd)
    if length:
        buf = ctypes.create_unicode_buffer(length + 1)
        user32.GetWindowTextW(hwnd, buf, length + 1)
        title = buf.value
        pid = wintypes.DWORD()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if needle in title or needle in pid_cmdline(pid.value):
            found.append((hwnd, title))
    return True

user32.EnumWindows(cb, 0)
for hwnd, title in found:
    user32.ShowWindow(hwnd, 9)  # SW_RESTORE (un-minimize)
    user32.SetWindowPos(hwnd, 0, x, y, w, h, 0x0004)  # SWP_NOZORDER
    user32.SetWindowPos(hwnd, -1, x, y, w, h, 0x0004)  # HWND_TOPMOST
    user32.SetWindowPos(hwnd, -2, x, y, w, h, 0x0004)  # HWND_NOTOPMOST (brings to front)
    print(f'moved hwnd={hwnd} title={title[:60]}')
if not found:
    print('NO_MATCH for', needle)
