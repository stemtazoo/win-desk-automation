# win-desk-automation

**Windows Desktop Automation Utility Package**
A unified Python toolkit for automating everyday business operations on Windows.
This library integrates **pyautogui**, **pywinauto**, **selenium**, and **playwright**, providing a consistent API layer (Interfaces) with pluggable implementations (Providers).

Windows 業務の自動化を簡単にするための Python パッケージです。
座標ベースの画面操作、Windowsネイティブアプリ操作、ブラウザ操作を共通のインターフェースで扱えるように設計されています。

---

## 🚀 Features / 主な機能

### Desktop Automation (pyautogui)

* Mouse control (move, click, drag)
* Keyboard input
* Screen capture
* Image-based element detection
* **Multi-display support (negative coordinates included)**

### Native App Automation (pywinauto)

* Attach to windows and dialogs
* Find controls by name/class
* Click, input text, read values
* Control tree inspection

### Browser Automation (selenium / playwright)

* Launch Chrome/Edge
* Locate elements (CSS/XPath)
* Click / type / screenshot
* Wait for elements

### Macro Execution Engine

* Cross-library unified macro steps
* Pause / interrupt mechanisms
* Reusable workflows

### Unified Architecture

```
interfaces/  →  Application-facing abstraction layer
providers/   →  pyautogui / pywinauto / selenium / playwright implementations
macros/      →  Multi-step workflow engine
```

---

## 📦 Installation / インストール

```bash
pip install -r requirements.txt
```

### Playwright を使用する場合（初回のみ）

```bash
playwright install
```

---

## 🧪 Quick Start Examples / クイックスタート例

### 1. Mouse automation (pyautogui)

```python
from win_desk_automation.interfaces.mouse import get_default_mouse_controller

mouse = get_default_mouse_controller()
mouse.move_to(100, 200)
mouse.click()
```

### 2. Native app automation (pywinauto)

```python
from win_desk_automation.providers.pywinauto.window_impl import PyWinAutoWindow

app = PyWinAutoWindow(app_path="notepad.exe")
app.open()
app.type_keys("Hello from automation!")
```

### 3. Browser automation (selenium)

```python
from win_desk_automation.providers.selenium.browser_impl import SeleniumBrowserController

browser = SeleniumBrowserController()
browser.open("https://example.com")
browser.click("#submit-button")
browser.close()
```

### 4. Mixed macro example

```python
from win_desk_automation.macros.models import Action
from win_desk_automation.macros.runner import run_actions

actions = [
    Action(type="mouse_move", params={"x": 100, "y": 200}),
    Action(type="mouse_click", params={}),
    Action(type="browser_open", params={"url": "https://google.com"}),
]

run_actions(actions)
```

---

## 📁 Project Structure / プロジェクト構成

```
src/win_desk_automation/
  interfaces/        # 抽象レイヤ（アプリ側が利用）
  providers/         # ライブラリ別の実装
    pyautogui/
    pywinauto/
    selenium/
    playwright/
  macros/            # マクロ実行エンジン
  utils/             # 共通ユーティリティ
```

---

## 🔧 Development Guide / 開発ガイド

### Run tests

```bash
pytest
```

### Coding Style

* PEP8 準拠
* Type hints を可能な限り利用
* SRS の FR / NFR / BR に対応づけた docstring を記述

---

## 📄 License

MIT

---

## 📘 Documentation

* Software Requirements Specification (SRS): `docs/srs.md`
* Architecture overview: `docs/architecture.md`
* API reference: `docs/api_reference.md`

---

必要に応じて README に追加したい項目（CI/CD、バッジ、よくある質問など）があれば教えてください！
