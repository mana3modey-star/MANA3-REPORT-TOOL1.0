[app]

title = MANA3 REPORT TOOL
package.name = mana3report
package.domain = org.mana3

source.dir = .
source.include_exts = py,json

version = 1.0

requirements = python3,kivy==2.3.1,pyjnius

orientation = portrait
fullscreen = 0

android.archs = arm64-v8a

android.permissions = INTERNET

[buildozer]

log_level = 2
warn_on_root = 1
android.api = 35
android.minapi = 24
