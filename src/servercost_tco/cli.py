import argparse
import json


def calculate_tco(
    promo_price: float,
    promo_months: int,
    renewal_price: float,
    setup_fee: float = 0.0,
    extra_ipv4_monthly: float = 0.0,
    horizon_months: int = 24,
) -> dict:
    promo_term = min(promo_months, horizon_months)
    renewal_term = max(0, horizon_months - promo_term)
    total_tco = (
        setup_fee
        + (promo_price * promo_term)
        + (renewal_price * renewal_term)
        + (extra_ipv4_monthly * horizon_months)
    )
    jump_pct = ((renewal_price - promo_price) / promo_price * 100.0) if promo_price > 0 else 0.0
    return {
        "horizon_months": horizon_months,
        "promo_price": round(promo_price, 2),
        "promo_months": promo_months,
        "renewal_price": round(renewal_price, 2),
        "setup_fee": round(setup_fee, 2),
        "extra_ipv4_monthly": round(extra_ipv4_monthly, 2),
        "total_tco": round(total_tco, 2),
        "effective_monthly": round(total_tco / horizon_months, 2),
        "renewal_jump_pct": round(jump_pct, 2),
    }


def gpu_monthly_730h(hourly_rate: float) -> float:
    return round(hourly_rate * 730.0, 2)


def _print_table(title: str, rows: list[tuple[str, str]]) -> None:
    col1 = max(len("Metric"), *(len(k) for k, _ in rows))
    col2 = max(len("Value"), *(len(v) for _, v in rows))
    sep = f"+-{'-' * col1}-+-{'-' * col2}-+"
    print(f"
{title}")
    print(sep)
    print(f"| {'Metric'.ljust(col1)} | {'Value'.ljust(col2)} |")
    print(sep)
    for k, v in rows:
        print(f"| {k.ljust(col1)} | {v.ljust(col2)} |")
    print(sep)


def main() -> None:
    p = argparse.ArgumentParser(description="ServerCostIndex 24-month TCO & 730h GPU calculator.")
    p.add_argument("--promo", type=float, help="Introductory monthly price")
    p.add_argument("--promo-months", type=int, default=12, help="Promo months (default: 12)")
    p.add_argument("--renewal", type=float, help="Regular monthly renewal price")
    p.add_argument("--setup", type=float, default=0.0, help="One-time setup fee")
    p.add_argument("--extra-ipv4", type=float, default=0.0, help="Extra IPv4 monthly cost")
    p.add_argument("--months", type=int, default=24, help="Horizon in months (default: 24)")
    p.add_argument("--gpu-hourly", type=float, help="Convert hourly GPU rate to 730h/mo estimate")
    p.add_argument("--json", action="store_true", help="Output raw JSON instead of formatted tables")
    args = p.parse_args()

    out = {}
    if args.promo is not None and args.renewal is not None:
        out["tco"] = calculate_tco(
            args.promo, args.promo_months, args.renewal, args.setup, args.extra_ipv4, args.months
        )
        out["tco_horizons"] = {
            f"{m}m": calculate_tco(args.promo, args.promo_months, args.renewal, args.setup, args.extra_ipv4, m)["total_tco"]
            for m in (12, 24, 36)
        }
    if args.gpu_hourly is not None:
        out["gpu_730h_monthly"] = gpu_monthly_730h(args.gpu_hourly)

    if not out:
        p.print_help()
        return

    if args.json:
        print(json.dumps(out, indent=2))
        return

    if "tco" in out:
        t = out["tco"]
        h = out["tco_horizons"]
        _print_table(
            "ServerCostIndex — Server TCO & Renewal Audit",
            [
                ("Intro / Promo Rate", f"{t['promo_price']:.2f} /mo ({t['promo_months']} mo)"),
                ("Regular Renewal Rate", f"{t['renewal_price']:.2f} /mo"),
                ("Renewal Jump", f"+{t['renewal_jump_pct']:.2f}%" if t["renewal_jump_pct"] > 0 else f"{t['renewal_jump_pct']:.2f}%"),
                ("Setup + Extra IPv4", f"{t['setup_fee']:.2f} setup + {t['extra_ipv4_monthly']:.2f}/mo IPv4"),
                ("12-Month TCO", f"{h['12m']:.2f}"),
                ("24-Month TCO", f"{h['24m']:.2f}"),
                ("36-Month TCO", f"{h['36m']:.2f}"),
                (f"Effective Monthly ({t['horizon_months']}m)", f"{t['effective_monthly']:.2f} /mo"),
            ],
        )

    if "gpu_730h_monthly" in out:
        _print_table(
            "ServerCostIndex — GPU 730h Normalization",
            [
                ("Hourly Rate", f"{args.gpu_hourly:.4f} /hr"),
                ("Monthly Equivalent (730h)", f"{out['gpu_730h_monthly']:.2f} /mo"),
            ],
        )

    print("
Compare 7,270+ verified offers: https://servercostindex.online/en/tools/global-infrastructure-map/")


if __name__ == "__main__":
    main()
