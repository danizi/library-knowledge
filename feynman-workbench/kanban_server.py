#!/usr/bin/env python3
"""知识看板服务。卡片存在同目录的 SQLite 里，局域网里的其他设备用打印出来的地址打开。"""

import json
import re
import socket
import sqlite3
import subprocess
import threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent


def find_repo(start):
    for path in [start, *start.parents]:
        if (path / "feynman-artifacts").is_dir():
            return path
    raise FileNotFoundError("找不到仓库根目录")


REPO = find_repo(ROOT)
INDEX_PATH = REPO / "INDEX.md"
DB_PATH = ROOT / "kanban.sqlite"
HTML_PATH = ROOT / "kanban.html"
PORT = 8741
LOCK = threading.Lock()


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def blocks_to_markdown(blocks):
    parts = []
    for block in blocks or []:
        kind = block.get("type")
        if kind == "text" and (block.get("text") or "").strip():
            parts.append(block["text"].strip())
        elif kind == "image":
            alt = (block.get("alt") or "").replace("[", "").replace("]", "")
            parts.append("![%s](%s)" % (alt, block.get("src") or ""))
        elif (block.get("source") or "").strip():
            source = str(block["source"]).rstrip("\n")
            parts.append("```mermaid\n%s\n```" % source)
    return "\n\n".join(parts)


def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS cards (
          id TEXT PRIMARY KEY,
          title TEXT NOT NULL DEFAULT '',
          code TEXT NOT NULL DEFAULT '',
          column_name TEXT NOT NULL DEFAULT 'todo',
          domain TEXT NOT NULL DEFAULT '',
          kind TEXT NOT NULL DEFAULT '',
          summary TEXT NOT NULL DEFAULT '',
          tags TEXT NOT NULL DEFAULT '[]',
          path TEXT NOT NULL DEFAULT '',
          body TEXT NOT NULL DEFAULT '',
          blocks TEXT NOT NULL DEFAULT '[]',
          position INTEGER NOT NULL DEFAULT 0,
          updated_at TEXT NOT NULL DEFAULT ''
        )
        """
    )
    have = {row[1] for row in conn.execute("PRAGMA table_info(cards)")}
    if "source_mtime" not in have:
        conn.execute("ALTER TABLE cards ADD COLUMN source_mtime TEXT NOT NULL DEFAULT ''")
    if "chapter" not in have:
        conn.execute("ALTER TABLE cards ADD COLUMN chapter TEXT NOT NULL DEFAULT ''")
    return conn


def card_from_row(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "code": row["code"],
        "column": row["column_name"],
        "domain": row["domain"],
        "chapter": row["chapter"] if "chapter" in row.keys() else row["domain"],
        "kind": row["kind"],
        "summary": row["summary"],
        "tags": json.loads(row["tags"] or "[]"),
        "path": row["path"],
        "body": row["body"],
        "blocks": json.loads(row["blocks"] or "[]"),
        "position": row["position"],
        "updatedAt": row["updated_at"],
    }


def clean_card(raw, index):
    column = raw.get("column") if raw.get("column") in ("todo", "doing", "review", "done") else "doing"
    blocks = raw.get("blocks") if isinstance(raw.get("blocks"), list) else []
    tags = raw.get("tags") if isinstance(raw.get("tags"), list) else []
    body = raw.get("body") if isinstance(raw.get("body"), str) else ""
    if not body:
        body = blocks_to_markdown(blocks)
    return {
        "id": str(raw.get("id") or ("card-%s" % index)),
        "title": str(raw.get("title") or "未命名"),
        "code": str(raw.get("code") or ""),
        "column": column,
        "domain": str(raw.get("chapter") or raw.get("domain") or ""),
        "chapter": str(raw.get("chapter") or raw.get("domain") or ""),
        "kind": str(raw.get("kind") or ""),
        "summary": str(raw.get("summary") or ""),
        "tags": [str(tag) for tag in tags],
        "path": str(raw.get("path") or ""),
        "body": body,
        "blocks": blocks,
        "position": int(raw["position"]) if isinstance(raw.get("position"), int) else index,
    }


def upsert(conn, card):
    conn.execute(
        """
        INSERT INTO cards (
          id, title, code, column_name, domain, kind, summary, tags, path, body, blocks, position, updated_at, source_mtime, chapter
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(id) DO UPDATE SET
          title = excluded.title,
          code = excluded.code,
          column_name = excluded.column_name,
          domain = excluded.domain,
          kind = excluded.kind,
          summary = excluded.summary,
          tags = excluded.tags,
          path = excluded.path,
          body = excluded.body,
          blocks = excluded.blocks,
          position = excluded.position,
          updated_at = excluded.updated_at,
          source_mtime = excluded.source_mtime,
          chapter = excluded.chapter
        """,
        (
            card["id"],
            card["title"],
            card["code"],
            card["column"],
            card["domain"],
            card["kind"],
            card["summary"],
            json.dumps(card["tags"], ensure_ascii=False),
            card["path"],
            card["body"],
            json.dumps(card["blocks"], ensure_ascii=False),
            card["position"],
            now(),
            card.get("source_mtime") or "",
            card.get("chapter") or card.get("domain") or "",
        ),
    )


LINK_RE = re.compile(r"\[([^\]]+)\]\(<([^>]+)>\)|\[([^\]]+)\]\(([^)\s]+)\)")


def chapter_name(heading):
    if heading.count(" · ") > 1:
        return heading
    if " · " in heading:
        return heading.split(" · ", 1)[1].strip()
    return heading


def index_entries():
    if not INDEX_PATH.exists():
        return []
    section = ""
    chapter = ""
    entries = []
    for line in INDEX_PATH.read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            chapter = chapter_name(line[4:].strip())
            continue
        if line.startswith("## "):
            section = line[3:].strip()
            chapter = ""
            continue
        label = chapter or section
        if not label or label in ("Android", "Web"):
            continue
        for match in LINK_RE.finditer(line):
            title = match.group(1) or match.group(3)
            path = (match.group(2) or match.group(4) or "").strip()
            if not path or path.startswith(("http://", "https://", "#")):
                continue
            entries.append({"title": title, "path": path, "chapter": label, "line": line.strip()})
    return entries


CODE_RE = re.compile(r"^([A-Z]{1,4}-\d{3}(?:\.\d{2})*)(?:\s|$)")


def code_of(title):
    title = (title or "").strip()
    if " | " in title:
        return title.split(" | ", 1)[0].strip()
    match = CODE_RE.match(title)
    return match.group(1) if match else ""


def one_line(text):
    for line in text.splitlines():
        stripped = line.strip().lstrip("#").strip()
        if stripped:
            return stripped[:180]
    return ""


def derive_column(line, text, exists):
    blob = line + "\n" + (text or "")[:800]
    if (not exists) or ("待建" in line):
        return "todo"
    if "仍待审查" in blob or "仍待审卡" in blob or "起草中" in blob or "待用户讲" in blob:
        return "review"
    return "doing"


def read_source(rel):
    target = (REPO / rel).resolve()
    try:
        target.relative_to(REPO.resolve())
    except ValueError:
        return "", "", False
    if not target.exists() or target.is_dir():
        return "", "", False
    if target.suffix.lower() not in (".md", ".txt"):
        return "", "", False
    stat = target.stat()
    return target.read_text(encoding="utf-8"), str(stat.st_mtime_ns), True


def unique_index_entries():
    """同一 path 在 INDEX 里可能出现多次（如 ACT/FG 交界 Demo）。看板只留一张。"""
    seen = set()
    unique = []
    for entry in index_entries():
        path = entry["path"]
        if path in seen:
            continue
        seen.add(path)
        unique.append(entry)
    return unique


def chapter_from_rel(rel):
    parts = Path(rel).parts
    if len(parts) >= 4 and parts[0] == "feynman-artifacts":
        if parts[2] == "cards":
            return parts[1]
        return parts[2]
    return ""


def card_file_entries():
    """概念卡和过程卡都以卡片目录为准。INDEX 还在时，只借用它的章名。"""
    index_by_path = {entry["path"]: entry for entry in unique_index_entries()}
    root = REPO / "feynman-artifacts"
    entries = []
    for path in sorted(root.glob("**/cards/*.md")):
        rel = path.relative_to(REPO).as_posix()
        indexed = index_by_path.get(rel)
        title = path.stem
        chapter = indexed["chapter"] if indexed else chapter_from_rel(rel)
        line = indexed["line"] if indexed else title
        entries.append({"title": title, "path": rel, "chapter": chapter, "line": line})
    return entries


def unique_source_entries():
    """先收卡片文件，再补索引里还没有对应文件的练习和待建项。"""
    seen = set()
    unique = []
    for entry in card_file_entries() + unique_index_entries():
        path = entry["path"]
        if path in seen:
            continue
        seen.add(path)
        unique.append(entry)
    return unique


def find_legacy_row(stored, path, card_id):
    """旧种子卡 id 不是 path:…，但 path 相同；迁移列状态后删掉旧行。"""
    for row in stored.values():
        if row["id"] == card_id:
            continue
        if (row["path"] or "") == path:
            return row
    return None


def sync_from_index(conn):
    stored = {row["id"]: row for row in conn.execute("SELECT * FROM cards").fetchall()}
    fresh_ids = set()
    for position, entry in enumerate(unique_source_entries()):
        file_body, mtime, exists = read_source(entry["path"])
        card_id = "path:" + entry["path"]
        fresh_ids.add(card_id)
        row = stored.get(card_id)
        legacy = None if row else find_legacy_row(stored, entry["path"], card_id)
        if exists:
            body = file_body
            source_mtime = mtime
        else:
            body = entry["line"]
            source_mtime = ""
        if row and row["source_mtime"] == source_mtime and (row["body"] or "").strip():
            body = row["body"]
        elif legacy and (legacy["body"] or "").strip() and not exists:
            body = legacy["body"]
        column = None
        if row and row["column_name"] in ("todo", "doing", "review", "done"):
            column = row["column_name"]
        elif legacy and legacy["column_name"] in ("todo", "doing", "review", "done"):
            column = legacy["column_name"]
        if column is None:
            column = derive_column(entry["line"], file_body, exists)
        summary = one_line(file_body) if exists else one_line(entry["line"])
        upsert(conn, {
            "id": card_id,
            "title": entry["title"],
            "code": code_of(entry["title"]),
            "column": column,
            "domain": entry["chapter"],
            "chapter": entry["chapter"],
            "kind": "",
            "summary": summary,
            "tags": [],
            "path": entry["path"],
            "body": body,
            "blocks": [],
            "position": position,
            "source_mtime": source_mtime,
        })
        if legacy:
            conn.execute("DELETE FROM cards WHERE id = ?", (legacy["id"],))
            stored.pop(legacy["id"], None)
    orphans = [card_id for card_id in stored if card_id not in fresh_ids]
    for card_id in orphans:
        conn.execute("DELETE FROM cards WHERE id = ?", (card_id,))
    conn.commit()


def list_cards(conn):
    sync_from_index(conn)
    fresh = {("path:" + entry["path"]) for entry in unique_source_entries()}
    rows = conn.execute("SELECT * FROM cards ORDER BY position, title").fetchall()
    return [card_from_row(row) for row in rows if row["id"] in fresh]

def seed_if_empty(conn):
    count = conn.execute("SELECT COUNT(*) FROM cards").fetchone()[0]
    if count or not HTML_PATH.exists():
        return
    html = HTML_PATH.read_text(encoding="utf-8")
    match = re.search(
        r'<script id="seed" type="application/json">(.*?)</script>',
        html,
        re.S,
    )
    if not match:
        return
    cards = json.loads(match.group(1))
    for index, raw in enumerate(cards):
        upsert(conn, clean_card(raw, index))
    conn.commit()


def lan_ips():
    ips = []
    try:
        out = subprocess.check_output(["ifconfig"], text=True, stderr=subprocess.DEVNULL)
        for line in out.splitlines():
            parts = line.strip().split()
            if len(parts) >= 2 and parts[0] == "inet" and parts[1] != "127.0.0.1":
                if parts[1] not in ips:
                    ips.append(parts[1])
    except (OSError, subprocess.CalledProcessError):
        pass
    if ips:
        return ips
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.connect(("8.8.8.8", 80))
        ips.append(sock.getsockname()[0])
        sock.close()
    except OSError:
        pass
    return ips


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        if args and str(args[0]).startswith("GET /api/cards "):
            return
        super().log_message(fmt, *args)

    def read_json(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length > 8 * 1024 * 1024:
            raise ValueError("太大")
        raw = self.rfile.read(length) if length else b""
        if not raw:
            return {}
        return json.loads(raw.decode("utf-8"))

    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def send_html(self):
        body = HTML_PATH.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ("/", "/kanban.html"):
            self.send_html()
            return
        if path == "/api/info":
            urls = ["http://127.0.0.1:%s/" % PORT]
            urls.extend("http://%s:%s/" % (ip, PORT) for ip in lan_ips())
            self.send_json(200, {"db": DB_PATH.name, "urls": urls})
            return
        if path == "/api/cards":
            with LOCK:
                conn = connect()
                try:
                    cards = list_cards(conn)
                finally:
                    conn.close()
            self.send_json(200, {"cards": cards})
            return
        self.send_json(404, {"error": "没有这个地址"})

    def do_POST(self):
        path = urlparse(self.path).path
        if path != "/api/cards":
            self.send_json(404, {"error": "没有这个地址"})
            return
        try:
            raw = self.read_json()
        except ValueError:
            self.send_json(413, {"error": "内容太大"})
            return
        except json.JSONDecodeError:
            self.send_json(400, {"error": "不是 JSON"})
            return
        with LOCK:
            conn = connect()
            try:
                count = conn.execute("SELECT COUNT(*) FROM cards").fetchone()[0]
                card = clean_card(raw, count)
                upsert(conn, card)
                conn.commit()
                row = conn.execute("SELECT * FROM cards WHERE id = ?", (card["id"],)).fetchone()
            finally:
                conn.close()
        self.send_json(200, {"card": card_from_row(row)})

    def do_PUT(self):
        path = unquote(urlparse(self.path).path)
        try:
            raw = self.read_json()
        except ValueError:
            self.send_json(413, {"error": "内容太大"})
            return
        except json.JSONDecodeError:
            self.send_json(400, {"error": "不是 JSON"})
            return
        if path == "/api/cards":
            cards = raw.get("cards") if isinstance(raw, dict) else None
            if not isinstance(cards, list):
                self.send_json(400, {"error": "需要 cards 数组"})
                return
            with LOCK:
                conn = connect()
                try:
                    conn.execute("DELETE FROM cards")
                    seen = set()
                    for index, item in enumerate(cards):
                        card = clean_card(item, index)
                        while card["id"] in seen:
                            card["id"] += "-2"
                        seen.add(card["id"])
                        card["position"] = index
                        upsert(conn, card)
                    conn.commit()
                    stored = list_cards(conn)
                finally:
                    conn.close()
            self.send_json(200, {"cards": stored})
            return
        if path == "/api/order":
            items = raw.get("items") if isinstance(raw, dict) else None
            if not isinstance(items, list):
                self.send_json(400, {"error": "需要 items 数组"})
                return
            with LOCK:
                conn = connect()
                try:
                    for item in items:
                        column = item.get("column") if item.get("column") in ("todo", "doing", "review", "done") else None
                        if column is None or "id" not in item:
                            continue
                        conn.execute(
                            "UPDATE cards SET column_name = ?, position = ?, updated_at = ? WHERE id = ?",
                            (column, int(item.get("position") or 0), now(), str(item["id"])),
                        )
                    conn.commit()
                finally:
                    conn.close()
            self.send_json(200, {"ok": True})
            return
        prefix = "/api/cards/"
        if not path.startswith(prefix) or path == prefix:
            self.send_json(404, {"error": "没有这个地址"})
            return
        card_id = path[len(prefix):]
        raw["id"] = card_id
        with LOCK:
            conn = connect()
            try:
                row = conn.execute("SELECT position, source_mtime FROM cards WHERE id = ?", (card_id,)).fetchone()
                card = clean_card(raw, row["position"] if row else 0)
                card["id"] = card_id
                card["source_mtime"] = row["source_mtime"] if row else ""
                if row:
                    card["position"] = row["position"]
                upsert(conn, card)
                conn.commit()
                stored = conn.execute("SELECT * FROM cards WHERE id = ?", (card_id,)).fetchone()
            finally:
                conn.close()
        self.send_json(200, {"card": card_from_row(stored)})

    def do_DELETE(self):
        path = unquote(urlparse(self.path).path)
        prefix = "/api/cards/"
        if not path.startswith(prefix):
            self.send_json(404, {"error": "没有这个地址"})
            return
        card_id = path[len(prefix):]
        with LOCK:
            conn = connect()
            try:
                conn.execute("DELETE FROM cards WHERE id = ?", (card_id,))
                conn.commit()
            finally:
                conn.close()
        self.send_json(200, {"ok": True})


def make_server():
    # 本机部分环境下对 :: 做 IPv6 双栈 bind 会一直挂起，优先用 IPv4。
    ThreadingHTTPServer.allow_reuse_address = True
    return ThreadingHTTPServer(("0.0.0.0", PORT), Handler)


def main():
    with LOCK:
        conn = connect()
        try:
            seed_if_empty(conn)
            count = conn.execute("SELECT COUNT(*) FROM cards").fetchone()[0]
        finally:
            conn.close()
    server = make_server()
    print("知识看板", flush=True)
    print("数据库  %s" % DB_PATH, flush=True)
    print("卡片    %s 张" % count, flush=True)
    print("本机    http://127.0.0.1:%s/" % PORT, flush=True)
    print("本机    http://localhost:%s/" % PORT, flush=True)
    for ip in lan_ips():
        print("局域网  http://%s:%s/" % (ip, PORT), flush=True)
    print("其他设备要和这台电脑在同一个网络，并且这个窗口保持开着。", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
