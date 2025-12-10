# examples/debug_template_match.py
"""
テンプレートマッチングの詳細を確認する
"""
from pathlib import Path
import cv2
import numpy as np
from mss import mss

from utils.displays import list_displays


def main():
    base_dir = Path(__file__).parent
    
    # テンプレート画像
    template_path = base_dir / "images" / "img_test3.png"
    
    if not template_path.exists():
        print(f"❌ テンプレート画像が見つかりません: {template_path}")
        return
    
    template = cv2.imread(str(template_path), cv2.IMREAD_COLOR)
    if template is None:
        print(f"❌ テンプレート画像の読み込みに失敗: {template_path}")
        return
    
    t_h, t_w = template.shape[:2]
    print("=" * 60)
    print("テンプレート画像情報:")
    print("=" * 60)
    print(f"Path: {template_path}")
    print(f"Size: {t_w} x {t_h}")
    print(f"Channels: {template.shape[2] if len(template.shape) > 2 else 1}")
    print()
    
    # 各ディスプレイでマッチングを試す
    displays = list_displays()
    sct = mss()
    
    output_dir = base_dir / "debug_match"
    output_dir.mkdir(exist_ok=True)
    
    for idx, di in enumerate(displays):
        print("=" * 60)
        print(f"Display {idx} ({di.id})")
        print("=" * 60)
        
        monitor = {
            "left": di.left,
            "top": di.top,
            "width": di.width,
            "height": di.height,
        }
        
        # スクリーンショット取得
        img = np.array(sct.grab(monitor))
        img_bgr = img[:, :, :3]
        
        print(f"Screenshot size: {img_bgr.shape[1]} x {img_bgr.shape[0]}")
        
        # テンプレートマッチング
        res = cv2.matchTemplate(img_bgr, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
        
        print(f"Match score: {max_val:.6f}")
        print(f"Match location: {max_loc}")
        print(f"Result matrix size: {res.shape}")
        
        # 上位5つのマッチ位置を表示
        res_flat = res.flatten()
        top5_indices = np.argsort(res_flat)[-5:][::-1]
        print("\nTop 5 match scores:")
        for i, idx_flat in enumerate(top5_indices, 1):
            score = res_flat[idx_flat]
            y = idx_flat // res.shape[1]
            x = idx_flat % res.shape[1]
            print(f"  {i}. Score: {score:.6f} at ({x}, {y})")
        
        # マッチング結果を画像として保存
        debug_img = img_bgr.copy()
        
        # ベストマッチに緑の矩形
        top_left = max_loc
        bottom_right = (max_loc[0] + t_w, max_loc[1] + t_h)
        cv2.rectangle(debug_img, top_left, bottom_right, (0, 255, 0), 3)
        
        # スコアを表示
        cv2.putText(debug_img, f"Best: {max_val:.3f}", 
                   (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
        
        # 上位5つの位置に青の矩形（薄く）
        for i, idx_flat in enumerate(top5_indices[1:], 2):
            score = res_flat[idx_flat]
            y = idx_flat // res.shape[1]
            x = idx_flat % res.shape[1]
            tl = (x, y)
            br = (x + t_w, y + t_h)
            cv2.rectangle(debug_img, tl, br, (255, 0, 0), 2)
            cv2.putText(debug_img, f"#{i}: {score:.3f}", 
                       (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
        
        output_path = output_dir / f"display_{idx}_{di.id}_detailed.png"
        cv2.imwrite(str(output_path), debug_img)
        print(f"\n✅ 保存完了: {output_path}")
        print()
    
    print("=" * 60)
    print("確認ポイント:")
    print("1. Display 1 のスコアが極端に低い場合 → テンプレート画像が間違っている")
    print("2. 上位5つのスコアが全て低い場合 → 画像が存在しない or サイズが違う")
    print("3. 緑の矩形が意図した場所にない場合 → 似た画像が他にある")
    print("=" * 60)


if __name__ == "__main__":
    main()