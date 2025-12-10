# スクショ・画像検索抽象IF（FR-005〜007）

# src/interfaces/screen.py
from __future__ import annotations
from typing import Protocol, Tuple, Optional, Union

# すでに書いてあるコメントなどはそのままでOKです

DisplayId = Union[int, str, None]


class ScreenController(Protocol):
    """FR-005〜FR-007, FR-000A/B: スクショ・画像検索抽象IF"""

    def find_image(
        self,
        image_path: str,
        display: DisplayId = None,
        confidence: float = 0.8,
    ) -> Optional[Tuple[int, int]]:
        """
        指定した画像が見つかった場合は中心座標 (x, y) を返す。
        見つからなければ None。

        display:
          - None: 全ディスプレイを対象に検索
          - int: list_displays()[index] のディスプレイだけを検索
          - str: DisplayInfo.id（例: "monitor_0"）で指定
        """
        ...


def get_default_screen_controller() -> ScreenController:
    from providers.pyautogui.screen_impl import PyAutoGuiScreenController
    return PyAutoGuiScreenController()
