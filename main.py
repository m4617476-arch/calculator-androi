"""
ماشین‌حساب موبایل (Kivy) — نسخهٔ اندروید
==========================================
همان منطق ماشین‌حساب دسکتاپ؛ فقط رابط کاربری برای لمس بازنویسی شده است.

اجرا روی کامپیوتر (اگر Kivy نصب باشد):
    python main.py
ساخت APK: با GitHub Actions انجام می‌شود (فایل .github/workflows/build-apk.yml).
"""

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label


# ==========================================================
#                    بک‌اند (بدون تغییر)
# ==========================================================

def compute(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            return None
        return a / b
    if op == "//":
        if b == 0:
            return None
        return a // b
    if op == "**":
        if a < 0 and b != int(b):
            raise ValueError("توان اعشاری با پایهٔ منفی پشتیبانی نمی‌شود")
        return a ** b
    raise ValueError("عملگر ناشناخته: " + str(op))


def format_result(value):
    value = round(float(value), 10)
    if value == int(value):
        return str(int(value))
    return str(value)


# ==========================================================
#                    رابط کاربری
# ==========================================================

BG = (0.118, 0.122, 0.133, 1)
SCREEN_BG = (0.067, 0.071, 0.078, 1)
FG = (1, 1, 1, 1)
MUTED = (0.60, 0.63, 0.65, 1)
BTN = (0.169, 0.176, 0.196, 1)
OP_BG = (0.227, 0.239, 0.263, 1)
ACCENT = (0.298, 0.553, 1.0, 1)
DANGER = (0.702, 0.255, 0.247, 1)

OP_MAP = {"÷": "/", "×": "*", "-": "-", "+": "+"}
SYMBOL = {"+": "+", "-": "−", "*": "×", "/": "÷"}

ROWS = [
    ["C", "±", "DEL", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
]


class CalculatorApp(App):
    title = "Calculator"

    def build(self):
        Window.clearcolor = BG

        # وضعیت
        self.current = "0"
        self.previous = None
        self.operator = None
        self.new_number = True

        root = BoxLayout(orientation="vertical", padding=dp(10), spacing=dp(8))

        # خط تاریخچه
        self.history = Label(
            text="", color=MUTED, font_size=dp(16),
            halign="right", valign="middle",
            size_hint_y=None, height=dp(26),
        )
        self.history.bind(size=lambda w, v: setattr(w, "text_size", v))

        # صفحهٔ اصلی
        self.screen = Label(
            text="0", color=FG, font_size=dp(42), bold=True,
            halign="right", valign="middle",
            size_hint_y=None, height=dp(96),
        )
        self.screen.bind(size=lambda w, v: setattr(w, "text_size", v))

        root.add_widget(self.history)
        root.add_widget(self.screen)

        # جدول دکمه‌ها
        grid = GridLayout(cols=4, spacing=dp(6), size_hint_y=1)
        for row in ROWS:
            for key in row:
                grid.add_widget(self.make_button(key))
        root.add_widget(grid)

        # ردیف پایین: 0 (دو برابر عرض)، نقطه، مساوی
        bottom = BoxLayout(
            orientation="horizontal", spacing=dp(6),
            size_hint_y=None, height=dp(76),
        )
        zero = self.make_button("0")
        zero.size_hint_x = 2
        bottom.add_widget(zero)
        bottom.add_widget(self.make_button("."))
        bottom.add_widget(self.make_button("="))
        root.add_widget(bottom)

        # کلید برگشت اندروید → خروج
        Window.bind(on_keyboard=self.on_key_down)

        return root

    # ---------- ساخت دکمه ----------
    def make_button(self, text):
        if text == "=":
            bg = ACCENT
        elif text == "C":
            bg = DANGER
        elif text in ("÷", "×", "-", "+"):
            bg = OP_BG
        else:
            bg = BTN

        size = dp(30) if len(text) == 1 else dp(22)
        btn = Button(
            text=text, font_size=size, bold=True,
            color=FG, background_color=bg,
            background_normal="", background_down="",
        )
        btn.bind(on_release=self.on_press)
        return btn

    # ---------- رویداد دکمه‌ها ----------
    def on_press(self, inst):
        t = inst.text
        if t.isdigit():
            self.press_digit(t)
        elif t == ".":
            self.press_dot()
        elif t in OP_MAP:
            self.press_operator(OP_MAP[t])
        elif t == "=":
            self.equals()
        elif t == "C":
            self.clear()
        elif t == "DEL":
            self.backspace()
        elif t == "±":
            self.toggle_sign()

    def press_digit(self, d):
        if self.new_number:
            self.current = d
            self.new_number = False
        elif self.current == "0":
            self.current = d
        else:
            self.current += d
        self.refresh()

    def press_dot(self):
        if self.new_number:
            self.current = "0."
            self.new_number = False
        elif "." not in self.current:
            self.current += "."
        self.refresh()

    def press_operator(self, op):
        if self.operator is not None and not self.new_number:
            if not self.evaluate():
                return
        self.previous = float(self.current)
        self.operator = op
        self.new_number = True
        self.refresh()

    def equals(self):
        if self.evaluate():
            self.previous = None
            self.operator = None
            self.new_number = True
            self.refresh()

    def clear(self):
        self.current = "0"
        self.previous = None
        self.operator = None
        self.new_number = True
        self.refresh()

    def backspace(self):
        if self.new_number:
            return
        self.current = self.current[:-1] or "0"
        if self.current in ("-", ""):
            self.current = "0"
        self.refresh()

    def toggle_sign(self):
        if self.current.startswith("-"):
            self.current = self.current[1:]
        elif self.current not in ("0", ""):
            self.current = "-" + self.current
        self.refresh()

    # ---------- محاسبه ----------
    def evaluate(self):
        if self.previous is None or self.operator is None:
            return False

        try:
            b = float(self.current)
        except ValueError:
            self.screen.text = "Error"
            return False

        try:
            result = compute(self.previous, self.operator, b)
            if result is None:
                self.screen.text = "÷ 0"
                self.new_number = True
                return False
            self.current = format_result(result)
        except ZeroDivisionError:
            self.screen.text = "÷ 0"
            self.new_number = True
            return False
        except (ValueError, TypeError, OverflowError):
            self.screen.text = "Error"
            return False

        return True

    # ---------- نمایش ----------
    def refresh(self):
        self.screen.text = self.current
        if self.operator is not None and self.previous is not None:
            self.history.text = f"{self.previous:g} {SYMBOL.get(self.operator, self.operator)}"
        else:
            self.history.text = ""

    # ---------- کلید سخت‌افزاری ----------
    def on_key_down(self, window, key, *args):
        if key == 27:          # دکمهٔ Back اندروید / Esc
            self.stop()
            return True
        return False


if __name__ == "__main__":
    CalculatorApp().run()
