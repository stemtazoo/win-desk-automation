# examples/debug_displays.py
"""
マルチディスプレイの座標系をデバッグするスクリプト
pywin32 と mss の座標系の違いを確認する
"""
from mss import mss
import win32api


def main():
    print("=" * 60)
    print("pywin32 (EnumDisplayMonitors) の情報:")
    print("=" * 60)
    
    monitors_win32 = []
    for idx, (hMonitor, hdcMonitor, rect) in enumerate(win32api.EnumDisplayMonitors()):
        left, top, right, bottom = rect
        width = right - left
        height = bottom - top
        monitors_win32.append({
            'index': idx,
            'left': left,
            'top': top,
            'right': right,
            'bottom': bottom,
            'width': width,
            'height': height,
        })
        print(f"Display {idx}:")
        print(f"  Position: ({left}, {top}) to ({right}, {bottom})")
        print(f"  Size: {width} x {height}")
        print(f"  Center: ({left + width // 2}, {top + height // 2})")
        print()

    print("=" * 60)
    print("mss の情報:")
    print("=" * 60)
    
    sct = mss()
    # mss.monitors[0] は全画面、[1:]が各ディスプレイ
    for idx, mon in enumerate(sct.monitors[1:], start=0):
        print(f"Display {idx}:")
        print(f"  Position: ({mon['left']}, {mon['top']})")
        print(f"  Size: {mon['width']} x {mon['height']}")
        print(f"  Center: ({mon['left'] + mon['width'] // 2}, {mon['top'] + mon['height'] // 2})")
        print()

    print("=" * 60)
    print("座標系の比較:")
    print("=" * 60)
    
    for idx in range(min(len(monitors_win32), len(sct.monitors) - 1)):
        win32_mon = monitors_win32[idx]
        mss_mon = sct.monitors[idx + 1]
        
        print(f"Display {idx}:")
        print(f"  pywin32: ({win32_mon['left']}, {win32_mon['top']}) {win32_mon['width']}x{win32_mon['height']}")
        print(f"  mss:     ({mss_mon['left']}, {mss_mon['top']}) {mss_mon['width']}x{mss_mon['height']}")
        
        # 差分をチェック
        diff_left = win32_mon['left'] - mss_mon['left']
        diff_top = win32_mon['top'] - mss_mon['top']
        diff_width = win32_mon['width'] - mss_mon['width']
        diff_height = win32_mon['height'] - mss_mon['height']
        
        if any([diff_left, diff_top, diff_width, diff_height]):
            print(f"  ⚠️  差異あり: left={diff_left}, top={diff_top}, width={diff_width}, height={diff_height}")
        else:
            print(f"  ✅ 一致")
        print()


if __name__ == "__main__":
    main()