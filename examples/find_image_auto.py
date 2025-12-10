# examples/find_image_auto.py
"""
全ディスプレイを自動的に検索し、見つかった位置にマウスを移動する
"""
from pathlib import Path
import time
import pyautogui

from interfaces.screen import get_default_screen_controller
from utils.displays import list_displays


def main() -> None:
    base_dir = Path(__file__).parent
    image_path = base_dir / "images" / "img_test3.png"   # 好きな画像に変えてOK

    if not image_path.exists():
        raise FileNotFoundError(f"画像が見つかりません: {image_path}")

    screen = get_default_screen_controller()
    displays = list_displays()

    print("=== 検出されたディスプレイ ===")
    for i, d in enumerate(displays):
        print(f"Display {i}: id={d.id}, rect=({d.left},{d.top})-({d.right},{d.bottom})")

    print("\n=== ディスプレイごとの検索結果 ===")
    best = None  # (score, display_index, display_info, (x, y))

    for idx, di in enumerate(displays):
        # ScreenController 側で「全画面 + この display に属するかチェック」
        pos = screen.find_image(str(image_path), display=idx, confidence=0.8)

        if pos is None:
            print(f"Display {idx} ({di.id}) -> NOT FOUND")
            continue

        gx, gy = pos
        print(f"Display {idx} ({di.id}) -> FOUND at global ({gx}, {gy})")

        # とりあえずその位置にマウスを移動して見せる
        print(f"  Moving mouse to ({gx}, {gy}) ...")
        pyautogui.moveTo(gx, gy, duration=0.4)
        time.sleep(3)

        # いまの実装だと ScreenController 側でベスト1件返しているので、
        # ここでは「最初に見つかったもの」をベスト扱いで良い
        if best is None:
            best = (1.0, idx, di, pos)  # score はダミーで 1.0 にしておく

    print("\n=== サマリー ===")
    if best is None:
        print("どのディスプレイでも見つかりませんでした。")
    else:
        _, idx, di, pos = best
        print(f"最終的な採用位置: Display {idx} ({di.id}) at {pos}")
        # 念のためもう一回そこにマウスを合わせる
        pyautogui.moveTo(pos[0], pos[1], duration=0.4)


if __name__ == "__main__":
    main()
