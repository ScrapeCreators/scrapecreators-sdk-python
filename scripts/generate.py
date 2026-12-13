"""Deterministic OpenAPI -> Python SDK method generator."""
from __future__ import annotations

import json
import keyword
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC_PATH = ROOT / "openapi" / "openapi.json"
OUT_PATH = ROOT / "src" / "scrapecreators" / "_generated.py"


def to_snake(text: str) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "_", text)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    s = re.sub(r"_+", "_", s).strip("_").lower()
    if not s or s[0].isdigit():
        s = f"p_{s}"
    if keyword.iskeyword(s) or s in {"self", "timeout", "headers"}:
        s = f"{s}_"
    return s


def method_name(http_method: str, path: str) -> str:
    clean = path.strip("/").replace("{", "").replace("}", "")
    parts = [to_snake(seg) for seg in clean.split("/") if seg]
    return f"{http_method.lower()}_{'_'.join(parts)}"


def extract_operations(spec: dict) -> list[dict]:
    ops: list[dict] = []
    seen_names: set[str] = set()
    for path, methods in spec.get("paths", {}).items():
        for m, op in methods.items():
            if m.lower() not in ("get", "post", "put", "delete", "patch"):
                continue
            name = method_name(m, path)
            if name in seen_names:
                suffix = 2
                while f"{name}_{suffix}" in seen_names:
                    suffix += 1
                name = f"{name}_{suffix}"
            seen_names.add(name)

            query_params: list[tuple[str, str, bool]] = []
            path_params: list[tuple[str, str]] = []
            for p in op.get("parameters", []):
                pname = p.get("name")
                if not pname:
                    continue
                loc = p.get("in", "query")
                py_name = to_snake(pname)
                if loc == "path":
                    path_params.append((py_name, pname))
                elif loc == "query":
                    query_params.append((py_name, pname, bool(p.get("required"))))

            body_props: list[tuple[str, str, bool]] = []
            rb = op.get("requestBody") or {}
            rb_schema = (rb.get("content") or {}).get("application/json", {}).get("schema") or {}
            req_body = set(rb_schema.get("required") or [])
            for bname in (rb_schema.get("properties") or {}).keys():
                body_props.append((to_snake(bname), bname, bname in req_body))

            ops.append({
                "name": name,
                "method": m.upper(),
                "path": path,
                "summary": (op.get("summary") or "").replace('"', "'"),
                "path_params": path_params,
                "query_params": query_params,
                "body_props": body_props,
            })
    return ops


def build_method(op: dict, is_async: bool) -> str:
    prefix = "async def" if is_async else "def"
    await_kw = "await " if is_async else ""
    sig_parts = ["self"]

    used_py: set[str] = set()
    path_args: list[tuple[str, str]] = []
    query_args: list[tuple[str, str]] = []
    body_args: list[tuple[str, str]] = []

    for py_name, wire in op["path_params"]:
        if py_name in used_py:
            continue
        used_py.add(py_name)
        path_args.append((py_name, wire))
        sig_parts.append(f"{py_name}: Any")

    if op["query_params"] or op["body_props"] or True:
        sig_parts.append("*")

    for py_name, wire, _req in op["query_params"]:
        if py_name in used_py:
            continue
        used_py.add(py_name)
        query_args.append((py_name, wire))
        sig_parts.append(f"{py_name}: Any = None")

    for py_name, wire, _req in op["body_props"]:
        if py_name in used_py:
            continue
        used_py.add(py_name)
        body_args.append((py_name, wire))
        sig_parts.append(f"{py_name}: Any = None")

    sig_parts.append("timeout: float | None = ...")
    sig_parts.append("headers: Mapping[str, str] | None = None")
    sig_parts.append("**extra_params: Any")

    lines = [
        f"    {prefix} {op['name']}(",
        *[f"        {p}," for p in sig_parts],
        "    ) -> Any:",
        f'        """{op["method"]} {op["path"]}' + (f" - {op['summary']}" if op["summary"] else "") + '"""',
    ]

    if path_args:
        lines.append(f'        _path = {op["path"]!r}')
        for py_name, wire in path_args:
            lines.append(f'        _path = _path.replace("{{{wire}}}", str({py_name}))')
    else:
        lines.append(f'        _path = {op["path"]!r}')

    if op["method"] in ("POST", "PUT", "PATCH") and (body_args or not query_args):
        lines.append("        _body: dict[str, Any] = {}")
        for py_name, wire in body_args:
            lines.append(f"        if {py_name} is not None: _body[{wire!r}] = {py_name}")
        lines.append("        if extra_params: _body.update({k: v for k, v in extra_params.items() if v is not None})")
        lines.append("        _params: dict[str, Any] = {}")
        for py_name, wire in query_args:
            lines.append(f"        if {py_name} is not None: _params[{wire!r}] = {py_name}")
        lines.append(
            f'        return {await_kw}self.request({op["method"]!r}, _path, params=_params or None, json_body=_body or None, timeout=timeout, headers=headers)'
        )
    else:
        lines.append("        _params: dict[str, Any] = {}")
        for py_name, wire in query_args:
            lines.append(f"        if {py_name} is not None: _params[{wire!r}] = {py_name}")
        lines.append("        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})")
        lines.append(
            f'        return {await_kw}self.request({op["method"]!r}, _path, params=_params or None, timeout=timeout, headers=headers)'
        )
    return "\n".join(lines)


def render(spec: dict) -> str:
    ops = extract_operations(spec)
    header = [
        '"""Auto-generated ScrapeCreators API methods from openapi/openapi.json.',
        "",
        "Do not edit manually. Run `python3 scripts/generate.py` to regenerate.",
        '"""',
        "from __future__ import annotations",
        "",
        "from typing import Any, Mapping",
        "",
        "OPERATIONS: tuple[tuple[str, str, str], ...] = (",
        *[f"    ({op['name']!r}, {op['method']!r}, {op['path']!r})," for op in ops],
        ")",
        "",
        "",
        "class _SyncGeneratedMixin:",
        "    request: Any",
        "",
    ]
    sync_methods = [build_method(op, is_async=False) for op in ops]
    async_header = [
        "",
        "",
        "class _AsyncGeneratedMixin:",
        "    request: Any",
        "",
    ]
    async_methods = [build_method(op, is_async=True) for op in ops]
    return "\n".join(header) + "\n\n".join(sync_methods) + "\n".join(async_header) + "\n\n".join(async_methods) + "\n"


def main() -> None:
    spec = json.loads(SPEC_PATH.read_text(encoding="utf-8"))
    content = render(spec)
    OUT_PATH.write_text(content, encoding="utf-8")
    ops = extract_operations(spec)
    print(f"Generated {len(ops)} sync + async methods -> {OUT_PATH}")


if __name__ == "__main__":
    main()
