# src/providers/pyautogui/screen_impl.py
from __future__ import annotations
from typing import Optional, Tuple, Union
from pathlib import Path

import cv2
import numpy as np
from mss import mss

from interfaces.screen import ScreenController
from utils.displays import list_displays, get_display

DisplayId = Union[int, str, None]


class PyAutoGuiScreenController(ScreenController):
    """FR-006 + FR-000A/B を mss + OpenCV で実装する版（mss座標系統一版）"""

    def find_image(
        self,
        image_path: str,
        display: DisplayId = None,
        confidence: float = 0.8,
    ) -> Optional[Tuple[int, int]]:
        """
        display:
          - None: すべてのモニタを順に検索し、最初に見つかった場所を返す
          - int / str: 指定ディスプレイのみ検索（見つからなければ None）
        """
        p = Path(image_path)
        if not p.exists():
            raise FileNotFoundError(f"画像ファイルが見つかりません: {p}")

        template = cv2.imread(str(p), cv2.IMREAD_COLOR)
        if template is None:
            raise ValueError(f"テンプレ画像の読み込みに失敗しました: {p}")

        t_h, t_w = template.shape[:2]

        # どのモニタを検索対象にするか決める
        if display is None:
            target_displays = list_displays()
        else:
            di = get_display(display)
            if di is None:
                return None
            target_displays = [di]

        sct = mss()
        best_match = None  # (score, global_x, global_y)

        for di in target_displays:
            # DisplayInfo は既に mss ベースなので、そのまま使える
            monitor = {
                "left": di.left,
                "top": di.top,
                "width": di.width,
                "height": di.height,
            }

            print(f"[DEBUG] Searching on {di.id}: {monitor}")

            img = np.array(sct.grab(monitor))
            # BGRA -> BGR
            img_bgr = img[:, :, :3]

            # テンプレートマッチング
            res = cv2.matchTemplate(img_bgr, template, cv2.TM_CCOEFF_NORMED)
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)

            print(f"[DEBUG] {di.id} match score: {max_val:.3f} (threshold: {confidence:.3f})")

            if max_val < confidence:
                continue

            # 局所座標（このモニタ内）
            local_x = max_loc[0] + t_w // 2
            local_y = max_loc[1] + t_h // 2

            # 仮想座標系（全体）に変換
            global_x = di.left + local_x
            global_y = di.top + local_y

            print(f"[DEBUG] Found at local ({local_x}, {local_y}) -> global ({global_x}, {global_y})")

            if best_match is None or max_val > best_match[0]:
                best_match = (max_val, global_x, global_y)

        if best_match is None:
            print("[DEBUG] No match found on any display")
            return None

        score, gx, gy = best_match
        print(f"[DEBUG] Best match: score={score:.3f}, pos=({gx}, {gy})")
        return (int(gx), int(gy))