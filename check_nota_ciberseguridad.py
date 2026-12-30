#!/usr/bin/env python3
"""Acceptance checks for the Spanish daily-cybersecurity editorial note."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


NOTE = "notas/ciberseguridad-vida-diaria.html"
ASSETS = (
    "img/notas/innova-clickfix-commons.png",
    "img/notas/innova-sms-phishing-commons.jpg",
    "img/notas/innova-falsa-alerta-commons.jpg",
)
SOURCE_LINKS = (
    "condusef.gob.mx",
    "incibe.es",
    "eset.com",
    "ssc.cdmx.gob.mx",
    "instructure.com",
    "sophos.com",
    "bitdefender.com",
    "ftc.gov",
    "mcafee.com",
)


def fail(message: str) -> int:
    print(f"FALTA {message}")
    return 1


def read_note(root: Path) -> str:
    path = root / NOTE
    if not path.is_file():
        raise FileNotFoundError(NOTE)
    return path.read_text(encoding="utf-8")


def check_page(root: Path) -> int:
    try:
        html = read_note(root)
    except FileNotFoundError as exc:
        return fail(str(exc))
    required = (
        "<h1>",
        "Los cinco ataques que pueden alcanzarte",
        "La regla de oro",
        "Revisar mi seguridad",
        'type="application/ld+json"',
        'property="og:type" content="article"',
        'rel="canonical"',
        'id="main"',
        "Fuentes y referencias",
        "Phishing escolar tras la brecha reclamada de Canvas",
    )
    for text in required:
        if text not in html:
            return fail(f"falta en la página: {text}")
    if len(re.findall(r"<h1\b", html)) != 1:
        return fail("la nota debe tener exactamente un h1")
    if "<table" not in html or "<caption" not in html:
        return fail("falta la tabla accesible de acciones por perfil")
    return ok("page")


def check_style(root: Path) -> int:
    css = (root / "css/style.css").read_text(encoding="utf-8")
    required = (
        "#0E7490",
        "#B54708",
        "min-height: 44px",
        "height: 44px",
        "height: 100dvh",
        "min-height: 100svh",
        "scrollbar-gutter: stable",
    )
    for text in required:
        if text not in css:
            return fail(f"falta mejora responsive/accesible en CSS: {text}")
    return ok("style")


def check_assets(root: Path) -> int:
    for relative in ASSETS:
        path = root / relative
        if not path.is_file() or path.stat().st_size < 1000:
            return fail(f"recurso visual ausente o vacío: {relative}")
    try:
        html = read_note(root)
    except FileNotFoundError as exc:
        return fail(str(exc))
    for relative in ASSETS:
        filename = Path(relative).name
        if filename not in html:
            return fail(f"recurso no usado en la nota: {filename}")
    for credit in ("Wikimedia Commons", "CC0", "CC BY-SA 4.0"):
        if credit not in html:
            return fail(f"falta crédito/licencia: {credit}")
    return ok("assets")


def check_nav(root: Path) -> int:
    expected = "https://innova-tech.com.mx/notas/ciberseguridad-vida-diaria.html"
    sitemap = (root / "sitemap.xml").read_text(encoding="utf-8")
    if expected not in sitemap:
        return fail("la nota no está en sitemap.xml")
    for filename in ("capacitaciones.html", "cursos.html", "contacto.html", "proyectos.html"):
        html = (root / filename).read_text(encoding="utf-8")
        if 'href="notas/ciberseguridad-vida-diaria.html"' not in html:
            return fail(f"falta enlace Notas en {filename}")
    return ok("nav")


def check_sources(root: Path) -> int:
    try:
        html = read_note(root)
    except FileNotFoundError as exc:
        return fail(str(exc))
    for domain in SOURCE_LINKS:
        if domain not in html:
            return fail(f"falta enlace a organismo o fuente: {domain}")
    if "no estaban verificadas" not in html and "no verificada" not in html:
        return fail("falta advertencia sobre cifras no verificadas de Canvas")
    return ok("sources")


def ok(name: str) -> int:
    print(f"OK {name}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("suite", choices=("page", "assets", "nav", "sources", "style", "all"))
    args = parser.parse_args()
    root = Path(args.root)
    checks = {
        "page": check_page,
        "assets": check_assets,
        "nav": check_nav,
        "sources": check_sources,
        "style": check_style,
    }
    suites = checks.values() if args.suite == "all" else (checks[args.suite],)
    for check in suites:
        if check(root):
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
