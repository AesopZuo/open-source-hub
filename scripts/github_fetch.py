#!/usr/bin/env python3
"""
github_fetch.py — 批量拉取 GitHub 项目指标，供五维评估参考。

用法:
  python scripts/github_fetch.py owner/repo1 owner/repo2 ...
  python scripts/github_fetch.py --json owner/repo   # 输出 JSON

依赖: gh CLI 已登录（gh auth login）。
"""
import json
import subprocess
import sys
import datetime


def fetch(repo):
    fields = "nameWithOwner,description,stargazerCount,forkCount,issues,"
    fields += "pushedAt,updatedAt,isArchived,licenseInfo,primaryLanguage,url"
    cmd = ["gh", "repo", "view", repo, "--json", fields]
    try:
        out = subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT, timeout=30)
        data = json.loads(out)
        data["snapshotDate"] = datetime.date.today().isoformat()
        return data
    except subprocess.CalledProcessError as e:
        return {"fullName": repo, "error": e.output.strip()}
    except Exception as e:
        return {"fullName": repo, "error": str(e)}


def render(repos):
    lines = []
    for r in repos:
        if "error" in r:
            lines.append(f"❌ {r['fullName']}: {r['error']}")
            continue
        lic = (r.get("licenseInfo") or {}).get("spdxId") or (r.get("licenseInfo") or {}).get("key") or "NONE"
        arch = " [ARCHIVED]" if r.get("isArchived") else ""
        lines.append(
            f"- {r['nameWithOwner']} ⭐{r.get('stargazerCount', 0)} | "
            f"pushed {str(r.get('pushedAt', ''))[:10]} | License: {lic}{arch}"
        )
        if r.get("description"):
            lines.append(f"    {r['description']}")
    return "\n".join(lines)


def main():
    args = sys.argv[1:]
    as_json = False
    if "--json" in args:
        as_json = True
        args = [a for a in args if a != "--json"]
    if not args:
        print(__doc__)
        sys.exit(2)
    repos = [fetch(x) for x in args]
    if as_json:
        print(json.dumps(repos, ensure_ascii=False, indent=2))
    else:
        print(render(repos))


if __name__ == "__main__":
    main()
