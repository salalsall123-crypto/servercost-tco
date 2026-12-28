# servercost-tco

[![PyPI version](https://img.shields.io/pypi/v/servercost-tco)](https://pypi.org/project/servercost-tco/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://github.com/salalsall123-crypto/servercost-tco/blob/main/LICENSE)

A lightweight, zero-dependency Python CLI and library for calculating **24-month Server Total Cost of Ownership (TCO)**, **renewal price jumps**, and **730-hour GPU monthly normalization**.

Built by **[ServerCostIndex](https://servercostindex.online/en/)** — an independent, zero-affiliate infrastructure intelligence directory ([Methodology](https://servercostindex.online/en/methodology/)).

---

## Install via PyPI or Download ZIP

### Option 1 — Install with `pip`
```bash
pip install servercost-tco
```
PyPI page: https://pypi.org/project/servercost-tco/

### Option 2 — Download Source ZIP
- **Direct ZIP Download:** https://github.com/salalsall123-crypto/servercost-tco/archive/refs/heads/main.zip
- **Install from ZIP:**
  ```bash
  pip install https://github.com/salalsall123-crypto/servercost-tco/archive/refs/heads/main.zip
  ```

---

## Usage Examples

### 1. Catch VPS Renewal Price Cliffs (24-Month TCO)
```bash
servercost-tco --promo 12.99 --promo-months 12 --renewal 28.99
```
Output:
```json
{
  "tco": {
    "horizon_months": 24,
    "total_tco": 503.76,
    "effective_monthly": 20.99,
    "renewal_jump_pct": 123.17
  }
}
```

### 2. Include Setup Fees & Extra IPv4 Costs
```bash
servercost-tco --promo 5.99 --promo-months 12 --renewal 5.99 --setup 0 --extra-ipv4 0.50 --months 24
```

### 3. Normalize Hourly GPU Rates to 730 Hours/Month (`365 × 24 ÷ 12`)
```bash
servercost-tco --gpu-hourly 1.99
```

### 4. Use in Python Scripts
```python
from servercost_tco import calculate_tco, gpu_monthly_730h

print(calculate_tco(promo_price=12.99, promo_months=12, renewal_price=28.99))
print(gpu_monthly_730h(1.99))
```

---

## Live Web Tools & 2026 Studies on ServerCostIndex
- **[Global Infrastructure, VPS & GPU Price Map](https://servercostindex.online/en/tools/global-infrastructure-map/)** — Filter 7,270+ explicitly located offers across 47 global hubs.
- **[24-Month Server TCO Calculator](https://servercostindex.online/en/calculator/)** — Model promo vs. renewal cliffs, setup fees, and VAT.
- **[Port 25 & KYC Policy Checker](https://servercostindex.online/en/tools/port-25-kyc-checker/)** — Screen open-default, self-service, ticket-gated, and blocked outbound SMTP policies.
- **[LLM VRAM Calculator](https://servercostindex.online/en/tools/llm-vram-calculator/)** — Size model weights + KV-cache across quantizations.
- **[Hugging Face GPU & LLM VRAM Space](https://huggingface.co/spaces/tradebordermai/llm-vram-and-gpu-tco-index)**
- **[2026 VPS vs. Cloud Renewal Trap Study (1,060 Plans)](https://servercostindex.online/en/guides/vps-vs-cloud-renewal-trap-study/)**
- **[2026 Extra IPv4 Pricing Gap Study (212 Offers)](https://servercostindex.online/en/guides/extra-ipv4-pricing-gap-study/)**
