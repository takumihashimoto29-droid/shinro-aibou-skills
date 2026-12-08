"""roadmap.json から dashboard.html を作る（外部への送信なし・標準ライブラリだけ）。

使い方:
    python build_dashboard.py <作業フォルダ>
例:
    python build_dashboard.py ./shinro-aibou

<作業フォルダ>/roadmap.json を読み、テンプレートにデータを埋め込んで
<作業フォルダ>/dashboard.html を書き直す。updated_at が空なら今の日時を入れる。
roadmap.json は version 2（なんで？のツリー tree.nodes を持つ形）。前の version 1 の形も
ダッシュボード側で読める（理想 → なんで？ → 経験 → 明日の一歩 のツリーにして表示する）。
Python 3.8 以上・標準ライブラリだけで動く。Claude Code・Codex など、どの道具から呼んでも同じ。
"""
import json
import sys
from datetime import datetime
from pathlib import Path

PLACEHOLDER = "/*ROADMAP_JSON*/"
TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "dashboard_template.html"


def main() -> int:
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "./shinro-aibou")
    data_path = folder / "roadmap.json"
    if not data_path.exists():
        print(f"roadmap.json が見つかりません: {data_path}", file=sys.stderr)
        return 1
    data = json.loads(data_path.read_text(encoding="utf-8"))
    if not data.get("updated_at"):
        data["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    # </script> で埋め込みが途切れないようにする
    payload = payload.replace("</", "<\\/").replace("<!--", "<\\!--")
    html = TEMPLATE.read_text(encoding="utf-8").replace(PLACEHOLDER, payload, 1)
    out = folder / "dashboard.html"
    out.write_text(html, encoding="utf-8")
    print(out.resolve())
    return 0


if __name__ == "__main__":
    sys.exit(main())
