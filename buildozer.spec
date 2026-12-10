[app]

# --- شناسهٔ برنامه ---
title = Calculator
package.name = calculator
package.domain = com.m4617476arch

# --- فایل‌ها ---
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf
source.exclude_dirs = .github,__pycache__

# --- نسخه ---
version = 0.1
android.numeric_version = 1

# --- پایتون و کتابخانه‌ها ---
requirements = python3,kivy==2.3.0

# --- ظاهر ---
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png

# --- اندروید ---
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = True
android.permissions =

# --- بوت‌استرپ ---
p4a.bootstrap = sdl2

# نسخهٔ پایدار python-for-android (روی پایتون ۳.۱۱ کار می‌کند، نه ۳.۱۴)
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
