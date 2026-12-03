# SuperMario.spec
import os

SKIP = {"build", "dist", "__pycache__", ".git", ".idea", ".vscode", "shots", ".github"}

datas = []
for _entry in sorted(os.listdir(".")):
    if not os.path.isdir(_entry):
        continue
    if _entry in SKIP or _entry.startswith("."):
        continue
    datas.append((_entry, _entry))

hiddenimports = [
    "c2server", "trojan",
    "PIL.ImageGrab", "PIL._imaging", "PIL.Image",
    "flask", "jinja2", "werkzeug", "certifi",
]

a = Analysis(
    ["main.py"], pathex=[], binaries=[], datas=datas,
    hiddenimports=hiddenimports, hookspath=[], runtime_hooks=[],
    excludes=["tkinter", "unittest"], noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name="SuperMario",
          debug=False, strip=False, upx=False, console=True)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name="SuperMario")