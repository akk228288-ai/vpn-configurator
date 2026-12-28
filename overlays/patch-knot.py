from pathlib import Path

app = Path("source/vpn-android/app")
component_src = Path("overlays/QrImageImport.tsx")
component_dst = app / "src/components/QrImageImport.tsx"
component_dst.parent.mkdir(parents=True, exist_ok=True)
component_dst.write_text(component_src.read_text(encoding="utf-8"), encoding="utf-8")

imp = app / "src/components/tabs/ImportTab.tsx"
src = imp.read_text(encoding="utf-8")
if 'from "@/components/QrImageImport"' not in src:
    import_anchor = 'import { useRef } from "react";'
    if import_anchor not in src:
        raise SystemExit("ImportTab import anchor not found")
    src = src.replace(import_anchor, import_anchor + '\nimport { QrImageImport } from "@/components/QrImageImport";', 1)
    anchor = '<div className="spread-row" style={{ marginTop: 12 }}>'
    if anchor not in src:
        raise SystemExit("ImportTab insertion anchor not found")
    src = src.replace(
        anchor,
        '<QrImageImport onDecoded={(value) => { onInputChange(value); onImport(value); }} />\n          ' + anchor,
        1,
    )
    imp.write_text(src, encoding="utf-8")

index = app / "src/index.css"
css = index.read_text(encoding="utf-8")
override = Path("overlays/knot-polish.css").read_text(encoding="utf-8")
if "KNOT_VISUAL_REFRESH_V1" not in css:
    index.write_text(css + "\n\n/* KNOT_VISUAL_REFRESH_V1 */\n" + override, encoding="utf-8")
