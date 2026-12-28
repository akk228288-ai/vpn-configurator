from pathlib import Path
import re

app = Path("source/vpn-android/app")\ncomponent_src = Path("overlays/QrImageImport.tsx")\ncomponent_dst = app / "src/components/QrImageImport.tsx"\ncomponent_dst.parent.mkdir(parents=True, exist_ok=True)\ncomponent_dst.write_text(component_src.read_text(encoding="utf-8"), encoding="utf-8")
imp = app / "src/components/tabs/ImportTab.tsx"
src = imp.read_text(encoding="utf-8")
if 'from "@/components/QrImageImport"' not in src:
    src = src.replace('import { useRef } from "react";', 'import { useRef } from "react";\nimport { QrImageImport } from "@/components/QrImageImport";')
    anchor = '<div className="spread-row" style={{ marginTop: 12 }}>'
    if anchor not in src:
        raise SystemExit("ImportTab insertion anchor not found")
    src = src.replace(anchor, '<QrImageImport onDecoded={(value) => { onInputChange(value); onImport(value); }} />\n          ' + anchor, 1)
    imp.write_text(src, encoding="utf-8")

index = app / "src/index.css"
css = index.read_text(encoding="utf-8")
override = Path("overlays/knot-polish.css").read_text(encoding="utf-8")
if "KNOT_VISUAL_REFRESH_V1" not in css:
    index.write_text(css + "\n\n/* KNOT_VISUAL_REFRESH_V1 */\n" + override, encoding="utf-8")
