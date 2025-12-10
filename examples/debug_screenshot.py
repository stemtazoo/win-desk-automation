# examples/debug_screenshot.py
"""
各ディスプレイのスクリーンショットを保存して、
mssが正しくキャプチャできているか確認する
"""
from pathlib import Path
import cv2
import numpy as np
from mss import mss

from utils.displays import list_displays


def main():
    output_dir = Path(__file__).parent / "debug_screenshots"
    output_dir.mkdir(exist_ok=True)
    
    displays = list_displays()
    sct = mss()
    
    print("各ディスプレイのスクリーンショットを保存します...")
    print(f"保存先: {output_dir}")
    print()
    
    for idx, di in enumerate(displays):
        monitor = {
            "left": di.left,
            "top": di.top,
            "width": di.width,
            "height": di.height,
        }
        
        print(f"Display {idx} ({di.id}):")
        print(f"  Position: ({di.left}, {di.top})")
        print(f"  Size: {di.width} x {di.height}")
        
        # スクリーンショット取得
        img = np.array(sct.grab(monitor))
        # BGRA -> BGR
        img_bgr = img[:, :, :3]
        
        # 保存
        output_path = output_dir / f"display_{idx}_{di.id}.png"
        cv2.imwrite(str(output_path), img_bgr)
        print(f"  保存完了: {output_path}")
        print()
    
    print("=" * 60)
    print("確認事項:")
    print("1. 各ディスプレイのスクショが正しくキャプチャされているか")
    print("2. Display 1 のスクショに探したい画像が含まれているか")
    print("3. 画像の色味やサイズが想定通りか")
    print("=" * 60)


if __name__ == "__main__":
    main()