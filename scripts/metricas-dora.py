#!/usr/bin/env python3
"""Coleta reprodutível das métricas de fluxo e entrega do SubMinder.

Fonte: GitHub (PRs, revisões e execuções do CI via `gh`).

Requisitos:
- Executar na raiz do repositório;
- CLI `gh` autenticada (`gh auth status`).

Uso:
    python3 scripts/metricas-dora.py --desde 2026-11-01 --ate 2026-11-30
    python3 scripts/metricas-dora.py --desde 2026-09-01 --ate 2026-10-19
"""

import argparse
import datetime as dt
import json
import statistics
import subprocess
import sys


def run(*cmd: str) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"Erro ao executar {' '.join(cmd)}:\n{result.stderr.strip()}")
    return result.stdout


def gh_json(*args: str):
    return json.loads(run("gh", *args))


def parse_iso(value: str | None) -> dt.datetime | None:
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00")) if value else None


def fmt_duration(hours: float | None) -> str:
    if hours is None:
        return "-"
    if hours < 1:
        return f"{hours * 60:.0f} min"
    if hours < 48:
        return f"{hours:.1f} h"
    return f"{hours / 24:.1f} d"


def collect_merges(desde: dt.datetime, ate: dt.datetime) -> list[dict]:
    prs = gh_json("pr", "list", "--state", "merged", "--limit", "200", "--json", "number")
    merges = []

    for item in prs:
        detail = gh_json(
            "pr",
            "view",
            str(item["number"]),
            "--json",
            "number,title,author,createdAt,mergedAt,commits,reviews",
        )
        merged_at = parse_iso(detail["mergedAt"])
        if not merged_at or not (desde <= merged_at <= ate):
            continue

        commits = sorted(parse_iso(c["committedDate"]) for c in detail["commits"])
        reviews = sorted((parse_iso(r["submittedAt"]), r["state"]) for r in detail["reviews"])
        created_at = parse_iso(detail["createdAt"])

        merges.append(
            {
                "number": detail["number"],
                "title": detail["title"],
                "author": detail["author"]["login"],
                "commits": commits,
                "first_commit": commits[0],
                "created": created_at,
                "merged": merged_at,
                "reviews": reviews,
                "lead": (merged_at - commits[0]).total_seconds() / 3600,
                "open_to_merge": (merged_at - created_at).total_seconds() / 3600,
                "review_wait": (reviews[0][0] - created_at).total_seconds() / 3600
                if reviews
                else None,
            }
        )

    return sorted(merges, key=lambda m: m["merged"])


def print_deployment_frequency(merges: list[dict]) -> None:
    print("\n== 1. Frequência de Implantação (merges na main por semana ISO) ==")
    weeks: dict[tuple[int, int], list[int]] = {}
    for m in merges:
        iso = m["merged"].isocalendar()
        weeks.setdefault((iso[0], iso[1]), []).append(m["number"])

    for (year, week), numbers in sorted(weeks.items()):
        print(f"  {year}-W{week:02d}: {len(numbers)} merge(s) -> PRs {numbers}")
    print(f"  Total: {len(merges)} merges")

    gaps = [
        ((curr["merged"] - prev["merged"]).total_seconds() / 3600, prev["number"], curr["number"])
        for prev, curr in zip(merges, merges[1:])
    ]
    if gaps:
        biggest = max(gaps)
        median_gap = statistics.median(g[0] for g in gaps)
        print(f"  Maior intervalo sem entrega: {fmt_duration(biggest[0])} (entre #{biggest[1]} e #{biggest[2]})")
        print(f"  Intervalo mediano entre merges: {fmt_duration(median_gap)}")


def print_lead_time_and_rework(merges: list[dict]) -> None:
    print("\n== 2. Tempo de Espera da Mudança (1º commit -> merge) ==")
    header = f"{'PR':>4}  {'Autor':<13} {'1º Commit':<12} {'Merge':<12} {'Lead Time':>9} {'PR->Merge':>9} {'Espera Rev.':>11}"
    print(header)
    print("-" * len(header))

    for m in merges:
        print(
            f"#{m['number']:<3}  {m['author']:<13} "
            f"{m['first_commit']:%d/%m %H:%M}  {m['merged']:%d/%m %H:%M}  "
            f"{fmt_duration(m['lead']):>9} {fmt_duration(m['open_to_merge']):>9} "
            f"{fmt_duration(m['review_wait']):>11}"
        )

    leads = sorted(m["lead"] for m in merges)
    print(
        f"\n  Resumo Lead Time: mín {fmt_duration(leads[0])} | mediana {fmt_duration(statistics.median(leads))} | "
        f"média {fmt_duration(statistics.mean(leads))} | máx {fmt_duration(leads[-1])}"
    )

    waits = sorted(m["review_wait"] for m in merges if m["review_wait"] is not None)
    unreviewed = [m["number"] for m in merges if m["review_wait"] is None]
    print(
        f"  Espera por revisão: {len(waits)} PRs com registro formal na API (mediana {fmt_duration(statistics.median(waits)) if waits else '-'}); "
        f"{len(unreviewed)} sem registro formal ({len(unreviewed) / len(merges) * 100:.0f}%) {unreviewed}"
    )

    print("\n  Lead Time por semana ISO:")
    iso_weeks = sorted({(m["merged"].isocalendar()[0], m["merged"].isocalendar()[1]) for m in merges})
    for year, week in iso_weeks:
        w_leads = [
            m["lead"]
            for m in merges
            if m["merged"].isocalendar()[0] == year and m["merged"].isocalendar()[1] == week
        ]
        print(
            f"    {year}-W{week:02d} (n={len(w_leads)}): mediana {fmt_duration(statistics.median(w_leads))} "
            f"(mín {fmt_duration(min(w_leads))}, máx {fmt_duration(max(w_leads))})"
        )

    print("\n  Lead Time por autor:")
    by_author: dict[str, list[float]] = {}
    for m in merges:
        by_author.setdefault(m["author"], []).append(m["lead"])
    for author, vals in sorted(by_author.items()):
        print(f"    {author:<13} (n={len(vals)}): mediana {fmt_duration(statistics.median(vals))}")

    print("\n== 3. Taxa de Retrabalho (PRs com CHANGES_REQUESTED) ==")
    changes = [
        (m["number"], m["lead"], m["review_wait"], len(m["reviews"]))
        for m in merges
        if any(state == "CHANGES_REQUESTED" for _, state in m["reviews"])
    ]
    for number, lead, wait, count in changes:
        print(f"  PR #{number}: lead {fmt_duration(lead)} | espera rev. {fmt_duration(wait)} | {count} revisões")
    print(f"  Total: {len(changes)}/{len(merges)} ({len(changes) / len(merges) * 100:.0f}%) PRs com ajustes solicitados")


def print_ci_stats(desde: dt.datetime, ate: dt.datetime) -> None:
    print("\n== 4. Execuções do Pipeline (CI) ==")
    runs = gh_json(
        "run",
        "list",
        "--limit",
        "200",
        "--json",
        "headBranch,event,conclusion,createdAt,updatedAt",
    )
    filtered = [
        r for r in sorted(runs, key=lambda x: x["createdAt"])
        if parse_iso(r["createdAt"]) and (desde <= parse_iso(r["createdAt"]) <= ate)
    ]

    durations = []
    for r in filtered:
        created = parse_iso(r["createdAt"])
        updated = parse_iso(r["updatedAt"])
        secs = (updated - created).total_seconds()
        durations.append(secs)
        print(
            f"  {r['createdAt'][:16]}  {r['headBranch']:<42} "
            f"{r['event']:<13} {r['conclusion']:<8} {secs:4.0f}s"
        )

    if durations:
        print(
            f"\n  Execuções: {len(durations)} | média {statistics.mean(durations):.0f}s | "
            f"mediana {statistics.median(durations):.0f}s | mín {min(durations):.0f}s | máx {max(durations):.0f}s"
        )


def print_flow_efficiency(merges: list[dict]) -> None:
    print("\n== 5. Eficiência de Fluxo (sessões de commit <= 60 min, mín. 30 min) ==")
    efficiencies = []
    for m in merges:
        sessions = []
        start = prev = m["commits"][0]
        for commit in m["commits"][1:]:
            if (commit - prev).total_seconds() <= 3600:
                prev = commit
            else:
                sessions.append((start, prev))
                start = prev = commit
        sessions.append((start, prev))

        active_min = sum(max((end - begin).total_seconds() / 60, 30) for begin, end in sessions)
        eff = (active_min / 60) / m["lead"]
        efficiencies.append(eff)
        print(
            f"  PR #{m['number']:<3} | lead {fmt_duration(m['lead']):>8} | "
            f"{len(sessions)} sessão(ões) | ativo ~{active_min:.0f} min | eficiência {eff * 100:5.1f}%"
        )

    print(
        f"\n  Resumo Eficiência: mediana {statistics.median(efficiencies) * 100:.1f}% | "
        f"média {statistics.mean(efficiencies) * 100:.1f}%"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--desde", default="2026-11-01", help="Data inicial (YYYY-MM-DD)")
    parser.add_argument("--ate", default="2026-11-30", help="Data final (YYYY-MM-DD)")
    args = parser.parse_args()

    desde = dt.datetime.fromisoformat(args.desde).replace(tzinfo=dt.timezone.utc)
    ate = dt.datetime.fromisoformat(args.ate).replace(
        hour=23, minute=59, second=59, tzinfo=dt.timezone.utc
    )

    merges = collect_merges(desde, ate)
    print(f"Período: {args.desde} a {args.ate} (UTC) | {len(merges)} merges analisados")
    if not merges:
        return

    print_deployment_frequency(merges)
    print_lead_time_and_rework(merges)
    print_ci_stats(desde, ate)
    print_flow_efficiency(merges)


if __name__ == "__main__":
    main()