# servercost-tco

**Languages:** [English](README.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Русский](README.ru.md)

Lightweight CLI and Python helper for calculating **24-month Server Total Cost of Ownership (TCO)**, **renewal price jumps**, and **730-hour GPU monthly normalization**.

Built by **[ServerCostIndex](https://servercostindex.online/en/)** — an independent, zero-affiliate infrastructure intelligence directory ([Methodology](https://servercostindex.online/en/methodology/)).

## Free Interactive Web Tools
- **[Global Infrastructure, VPS & GPU Price Map](https://servercostindex.online/en/tools/global-infrastructure-map/)** — Filter 7,270+ explicitly located offers across 47 global hubs.
- **[24-Month Server TCO Calculator](https://servercostindex.online/en/calculator/)** — Model promo vs. renewal cliffs, setup fees, and VAT.
- **[Port 25 & KYC Policy Checker](https://servercostindex.online/en/tools/port-25-kyc-checker/)** — Screen outbound SMTP policies before provisioning.
- **[LLM VRAM Calculator](https://servercostindex.online/en/tools/llm-vram-calculator/)** — Size model weights + KV-cache across quantizations.
- **[IP Subnet & BYOIP Calculator](https://servercostindex.online/en/tools/ip-subnet-calculator/)** — Compare extra IPv4 fees vs. `/24` BYOIP.

## Installation & Usage
```bash
pip install servercost-tco
servercost-tco --promo 12.99 --promo-months 12 --renewal 28.99
servercost-tco --gpu-hourly 1.99
```

## 2026 Empirical Studies
- [VPS vs. Cloud Renewal Trap Study (1,060 Plans)](https://servercostindex.online/en/guides/vps-vs-cloud-renewal-trap-study/)
- [Extra IPv4 10x Pricing Gap Study (212 Offers)](https://servercostindex.online/en/guides/extra-ipv4-pricing-gap-study/)

### Table vs. JSON Output
By default `servercost-tco` prints a formatted table (12m/24m/36m TCO + renewal jump). Pass `--json` for machine-readable JSON.
