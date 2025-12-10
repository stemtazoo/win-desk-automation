# src/utils/displays.py
from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional, Tuple, Union

from mss import mss


@dataclass
class DisplayInfo:
    """1枚のディスプレイに関する情報。

    Windows の仮想座標空間をそのまま使う。
    左側のモニタは x が負になる場合がある。
    """
    id: str      # "monitor_0" などの内部ID
    left: int
    top: int
    right: int
    bottom: int

    @property
    def width(self) -> int:
        return self.right - self.left

    @property
    def height(self) -> int:
        return self.bottom - self.top

    @property
    def rect(self) -> Tuple[int, int, int, int]:
        """pyautogui の region=(left, top, width, height) 用。"""
        return (self.left, self.top, self.width, self.height)

    @property
    def center(self) -> Tuple[int, int]:
        """ディスプレイ中央の絶対座標。"""
        return (self.left + self.width // 2, self.top + self.height // 2)


def list_displays() -> List[DisplayInfo]:
    """FR-000A: 複数ディスプレイの座標系を列挙する。
    
    mss のモニタ情報を使用することで、DPIスケーリングの影響を受けずに
    物理解像度ベースの座標系を取得する。
    """
    monitors: List[DisplayInfo] = []
    sct = mss()

    # mss.monitors[0] は全画面の情報なのでスキップ
    # mss.monitors[1:] が各ディスプレイの情報
    for idx, mon in enumerate(sct.monitors[1:]):
        left = mon["left"]
        top = mon["top"]
        width = mon["width"]
        height = mon["height"]
        
        monitors.append(
            DisplayInfo(
                id=f"monitor_{idx}",
                left=left,
                top=top,
                right=left + width,
                bottom=top + height,
            )
        )

    return monitors


DisplayId = Union[int, str, None]


def get_display(identifier: DisplayId) -> Optional[DisplayInfo]:
    """FR-000B: index または id から DisplayInfo を取得する。

    identifier:
      - None なら None（＝全画面）
      - int なら 0 based index
      - str なら DisplayInfo.id（例: "monitor_0"）として検索
    """
    if identifier is None:
        return None

    monitors = list_displays()

    if isinstance(identifier, int):
        if 0 <= identifier < len(monitors):
            return monitors[identifier]
        return None

    # str の場合
    for m in monitors:
        if m.id == identifier:
            return m

    return None