#!/usr/bin/env python3
"""Synchronizuje wspólne pliki wiedzy między wtyczkami (źródło: medical-ads, a dla prawo-ai: shelly).
Użycie: python3 tools/sync.py [--check]. Z --check tylko pokazuje rozbieżności."""
import argparse, filecmp, os, shutil, subprocess, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "plugins")
P = lambda *a: os.path.normpath(os.path.join(ROOT, *a))

PARY = [  # (źródło, [kopie])
    (P("shelly", "reference", "prawo-ai.md"), [P("shelly-med", "reference", "prawo-ai.md"), P("medical-ads", "reference", "prawo-ai.md")]),
    (P("medical-ads", "reference", "medycyna", "prawo-medyczne.md"), [P("shelly-med", "reference", "medycyna", "prawo-medyczne.md")]),
    (P("medical-ads", "reference", "medycyna", "merytoryka.md"), [P("shelly-med", "reference", "medycyna", "merytoryka.md")]),
    (P("medical-ads", "reference", "medycyna", "frazy.tsv"), [P("shelly-med", "reference", "medycyna", "frazy.tsv"), P("shelly-meta", "reference", "medycyna", "frazy.tsv")]),
    (P("medical-ads", "scripts", "generuj_frazy.py"), [P("shelly-med", "scripts", "generuj_frazy.py"), P("shelly-meta", "scripts", "generuj_frazy.py")]),
    (P("medical-ads", "scripts", "frazy.py"), [P("shelly-med", "scripts", "frazy.py"), P("shelly-meta", "scripts", "frazy.py")]),
    (P("medical-ads", "wiedza", "09-meta-zasady-pierwotne.md"), [P("shelly-meta", "reference", "zasady-meta.md")]),
    (P("shelly", "reference", "kontrole.md"), [P("shelly-med", "reference", "kontrole.md"), P("medical-ads", "reference", "kontrole.md")]),
    (P("shelly", "reference", "receptury.md"), [P("shelly-med", "reference", "receptury.md"), P("medical-ads", "reference", "receptury.md"), P("shelly-meta", "reference", "receptury.md")]),
]

def main():
    a = argparse.ArgumentParser(); a.add_argument("--check", action="store_true"); a = a.parse_args()
    roznice = 0
    for src, kopie in PARY:
        for k in kopie:
            if not os.path.exists(k) or not filecmp.cmp(src, k, shallow=False):
                roznice += 1
                print(("ROZBIEŻNE " if a.check else "KOPIUJĘ   ") + os.path.relpath(src, ROOT) + " -> " + os.path.relpath(k, ROOT))
                if not a.check:
                    os.makedirs(os.path.dirname(k), exist_ok=True); shutil.copyfile(src, k)
    # kopia instrukcji agenta Shelly dla ShellyMed (bez frontmattera)
    s = open(P("shelly", "agents", "shelly.md"), encoding="utf-8").read().split("---", 2)[2]
    baza = P("shelly-med", "reference", "shelly-baza.md")
    nowy = "<!-- Kopia instrukcji agenta Shelly (plugins/shelly/agents/shelly.md) bez frontmattera. Przy zmianach w Shelly skopiuj ponownie. -->\n" + s
    if not os.path.exists(baza) or open(baza, encoding="utf-8").read() != nowy:
        roznice += 1; print(("ROZBIEŻNE " if a.check else "KOPIUJĘ   ") + "shelly/agents/shelly.md -> shelly-med/reference/shelly-baza.md")
        if not a.check: open(baza, "w", encoding="utf-8").write(nowy)
    print("Rozbieżności:", roznice)
    sys.exit(1 if (a.check and roznice) else 0)

if __name__ == "__main__":
    main()
