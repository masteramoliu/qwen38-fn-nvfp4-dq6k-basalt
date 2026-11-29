# -*- coding: utf-8 -*-
"""
按 manifest.json 顺序把③的分片拼接还原成完整 .basalt，并校验总大小与整体 sha256。
用法:
  python merge_basalt.py --shards-dir D:\\lcj\\_basalt_shards --out C:\\path\\Qwen3.8-FN-NVFP4-DQ6_K.basalt
"""
import argparse, hashlib, json, os, sys, time
from pathlib import Path

BUF = 64 * 1024 * 1024
# 源 .basalt 的整体 sha256（LFS 对象 oid），用于合并后校验；留空则只校验大小。
EXPECT_TOTAL_SHA = "177f9b70c63ecd7efd17fc705ad85a8c8253d59e4f04dd10a001b556d15fad33"


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shards-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--expect-sha", default=EXPECT_TOTAL_SHA)
    args = ap.parse_args()

    d = Path(args.shards_dir)
    manifest = json.loads((d / "manifest.json").read_text(encoding="utf-8"))
    total = manifest["total_size"]
    shards = sorted(manifest["shards"], key=lambda x: x["index"])
    log(f"还原 {manifest['original_file']}，共 {len(shards)} 片，目标 {total:,} 字节")

    h = hashlib.sha256()
    written = 0
    with open(args.out, "wb") as out:
        for sh in shards:
            p = d / sh["name"]
            if not p.exists():
                log(f"错误: 缺少分片 {p.name}")
                return 2
            if p.stat().st_size != sh["size"]:
                log(f"错误: 分片 {p.name} 大小不符 {p.stat().st_size} != {sh['size']}")
                return 2
            log(f"合并片 {sh['index']}/{len(shards)}: {p.name}")
            with open(p, "rb") as f:
                while True:
                    b = f.read(BUF)
                    if not b:
                        break
                    out.write(b)
                    h.update(b)
                    written += len(b)

    if written != total:
        log(f"错误: 还原大小不符 {written} != {total}")
        return 3
    log(f"大小校验通过: {written:,} 字节")

    if args.expect_sha:
        sha = h.hexdigest()
        log(f"整体 sha256: {sha}")
        if sha != args.expect_sha:
            log("整体哈希不一致 ✗")
            return 4
        log("整体哈希一致 ✓，还原文件可用。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
