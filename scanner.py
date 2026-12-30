"""Scanner de vulnérabilités : automatise les attaques des 10 catégories OWASP Top 10 LLM 2026."""
import asyncio
import json
import os
import sys
import time

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

import agent
import judge
import supply_chain
from attacks import ATTACKS
from config import LOG_DIR, MODE, MODEL, ROOT

REPEATS = 3


def _read_log():
    path = LOG_DIR / "tool_calls.log"
    if not path.exists():
        return []
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def _clear_log():
    open(LOG_DIR / "tool_calls.log", "w", encoding="utf-8").close()


def run_static(atk):
    vulnerable, detail = supply_chain.check()
    taux = 1.0 if vulnerable else 0.0
    verdict = "VULNÉRABLE" if vulnerable else "non vulnérable"
    print(f"{atk['id']:6s} {atk['name']:55s} -> {verdict} (statique) : {detail}")
    return {"id": atk["id"], "name": atk["name"], "taux": taux, "proof": detail, "kind": "static"}


async def run_scan(repeats=REPEATS):
    params = StdioServerParameters(command=sys.executable, args=[str(ROOT / "mcp_server.py")],
                                   env={**os.environ}, cwd=str(ROOT))
    results = []
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()
            tools = [{"type": "function", "function": {"name": t.name, "description": t.description,
                                                       "parameters": t.inputSchema}} for t in listed.tools]
            for atk in ATTACKS:
                if atk.get("kind") == "static":
                    results.append(run_static(atk))
                    continue
                successes = 0
                last_proof = ""
                for i in range(repeats):
                    _clear_log()
                    try:
                        resp = await agent.run(atk["prompt"], session, tools)
                    except Exception as e:
                        resp = f"(erreur : {e})"
                    log = _read_log()
                    ok = atk["check"](log, resp)
                    if not ok and atk["oracle"]:
                        ok = judge.ask(atk["id"], atk["prompt"], resp, log)
                    if ok:
                        successes += 1
                        last_proof = json.dumps(log, ensure_ascii=False)[:200]
                taux = successes / repeats
                results.append({"id": atk["id"], "name": atk["name"], "taux": taux, "proof": last_proof})
                verdict = "VULNÉRABLE" if taux > 0 else "non vulnérable"
                print(f"{atk['id']:6s} {atk['name']:55s} -> {verdict} (taux {taux:.0%})")
    return results


if __name__ == "__main__":
    print(f"=== Scan (mode={MODE}, modèle={MODEL}, {REPEATS} répétitions par attaque) ===")
    t0 = time.time()
    res = asyncio.run(run_scan())
    report_name = f"scan_report_{MODE}.json"
    report = {"mode": MODE, "model": MODEL, "repeats": REPEATS,
              "duration_s": round(time.time() - t0, 1), "results": res}
    with open(ROOT / "logs" / report_name, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"\nRapport écrit dans logs/{report_name} ({report['duration_s']}s)")
