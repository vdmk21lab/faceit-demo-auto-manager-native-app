# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['native_host.py'],
    pathex=[],
    binaries=[],
    # VERSION is the single source of truth for the version string; both
    # native_host.py and installer.iss read it. Bundling it as a data file
    # means the frozen .exe can read it from sys._MEIPASS at startup.
    datas=[('VERSION', '.')],
    hiddenimports=['path_finder', 'version', 'zstandard', 'pyperclip', 'demoparser2'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='faceit_demo_native_host',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
