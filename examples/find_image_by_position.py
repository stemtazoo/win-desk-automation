# examples/find_image_by_position.py
"""
ディスプレイの物理位置（left座標）で識別する安定版
"""
from pathlib import Path
import time
import pyautogui

from interfaces.screen import get_default_screen_controller
from utils.displays import list_displays


def get_display_by_position(left_coord: int):
    """left座標でディスプレイを特定"""
    displays = list_displays()
    for d in displays:
        if d.left == left_coord:
            return d
    return None


def main() -> None:
    print("=== Displays (物理位置順) ===")
    displays = list_displays()
    
    # left座標でソート（左から右へ）
    displays_sorted = sorted(displays, key=lambda d: d.left)
    
    for d in displays_sorted:
        print(f"{d.id}: left={d.left}, size={d.width}x{d.height}, center={d.center}")
    
    screen = get_default_screen_controller()
    base_dir = Path(__file__).parent
    
    # 物理位置で各ディスプレイを指定
    # 実際の環境に合わせて調整してください
    display_configs = [
        {"left": 0, "name": "メインディスプレイ", "image": "img_test3.png"},
        {"left": 2880, "name": "中央ディスプレイ", "image": "img_test3.png"},
        {"left": 5760, "name": "右ディスプレイ", "image": "img_test3.png"},
    ]
    
    print("\n=== 位置ベースで検索 ===")
    for config in display_configs:
        left = config["left"]
        name = config["name"]
        image_file = config["image"]
        
        # このleft座標のディスプレイを取得
        target_display = get_display_by_position(left)
        if target_display is None:
            print(f"⚠️  left={left} のディスプレイが見つかりません（{name}）")
            continue
        
        image_path = base_dir / "images" / image_file
        if not image_path.exists():
            print(f"⚠️  画像ファイルが見つかりません: {image_path}")
            continue
        
        print(f"\n{name} (left={left}, {target_display.id}):")
        pos = screen.find_image(str(image_path), display=target_display.id, confidence=0.6)
        
        if pos:
            print(f"  ✅ 発見: {pos}")
            print(f"  マウスを移動します...")
            pyautogui.moveTo(pos[0], pos[1], duration=0.4)
            time.sleep(2)
        else:
            print(f"  ❌ 見つかりませんでした")


if __name__ == "__main__":
    main()