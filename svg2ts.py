import sys
from pathlib import Path

def convert_svg_to_ts(svg_path: Path):
    if not svg_path.exists():
        print(f"[ERROR] File not found: {svg_path}")
        return
    svg_content = svg_path.read_text(encoding="utf-8")
    svg_safe = svg_content.replace("`", "\\`")
    var_name = svg_path.stem.replace("-", "_").replace(" ", "_")
    if var_name[0].isdigit():
        var_name = "_" + var_name
    ts_content = f"export const {var_name}Svg = `\n{svg_safe}\n` as const;\n"

    out_path = svg_path.with_suffix(".ts")
    out_path.write_text(ts_content, encoding="utf-8")

    print(f"[OK] {svg_path.name} → {out_path.name}")

def main():
    if len(sys.argv) < 2:
        print("Usage: Drag and drop a .svg file onto the exe")
        return

    for file_path in sys.argv[1:]:
        p = Path(file_path)
        if p.suffix.lower() == ".svg":
            convert_svg_to_ts(p)
        else:
            print(f"[SKIP] Not an SVG file: {file_path}")

if __name__ == "__main__":
    main()
