# -*- mode: python ; coding: utf-8 -*-
a = Analysis(['harris_matrix_editor_v12_super_engine.py'], pathex=[], binaries=[], datas=[], hiddenimports=['reportlab','cairosvg'], hookspath=[], hooksconfig={}, runtime_hooks=[], excludes=[], noarchive=False)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, a.binaries, a.datas, [], name='HarrisMatrixEditorV12SUPERENGINE', debug=False, bootloader_ignore_signals=False, strip=False, upx=True, console=False)
