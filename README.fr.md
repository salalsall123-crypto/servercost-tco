# servercostindex-online (`sci` v0.3.0 · Français)

**Langues :** [English](README.md) | [Français](README.fr.md) | [简体中文](README.zh-CN.md)

**CLI Python 3.8+ sans dépendance externe pour auditer hors-ligne le CPU steal d'un VPS, les failles UFW/Docker, la compatibilité CUDA/VRAM et le TCO réel sur 24 mois (`TCO24`).**

Aligné sur le **Standard de Comparaison Serveur 2027 (`SCI-2027.1`)** et le **Registre des 8 Groupes de Normes Institutionnelles (`SCI-STD-2027.1`)**.

## Tutoriel Vidéo (YouTube)
- **Installation CLI et test en direct du TCO24 :** https://youtu.be/3INfcYu5y3s

## Démarrage rapide en 5 secondes (sans polluer le système)
```bash
uvx servercostindex-online vps --repeat 3
uvx servercostindex-online firewall
uvx servercostindex-online find "4gb vps" --compare
uvx servercostindex-online standards
```
*(Également disponible via `pip install servercostindex-online`.)*

## Normes, Registre & Liens Officiels
- **Standard de Comparaison `SCI-2027.1` :** https://servercostindex.online/en/research/comparison-standard-2027/
- **Registre des Normes & Méthodologie (`SCI-STD-2027.1` — NIST, ISO/IEC, FinOps, IETF RFC 5321/6409, SPEC, MLCommons, RIPE NCC, CSA) :** https://servercostindex.online/fr/normes-et-methodologie/
- **Comparateur Temps Réel & Méthodologie :** https://servercostindex.online/fr/tools/compare-plans/ | https://servercostindex.online/fr/methodology/
- **Dépôt Open Schemas (GitHub) :** https://github.com/salalsall123-crypto/servercostindex-tco-tools
- **Paquet PyPI (`v0.3.0`) :** https://pypi.org/project/servercostindex-online/
- **Archive Zenodo DOI :** https://doi.org/10.5281/zenodo.25799183
- **Miroir Framagit (FR) :** https://framagit.org/salaheddine/servercostindex-online
