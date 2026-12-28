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
    total_tco = setup_fee + (promo_price * promo_term) + (renewal_price * renewal_term) + (extra_ipv4_monthly * horizon_months)
    jump_pct = ((renewal_price - promo_price) / promo_price * 100.0) if promo_price > 0 else 0.0
    return {
        "horizon_months": horizon_months,
        "total_tco": round(total_tco, 2),
        "effective_monthly": round(total_tco / horizon_months, 2),
        "renewal_jump_pct": round(jump_pct, 2),
    }


def gpu_monthly_730h(hourly_rate: float) -> float:
    return round(hourly_rate * 730.0, 2)


def main() -> None:
    p = argparse.ArgumentParser(description="ServerCostIndex 24-month TCO & 730h GPU calculator.")
    p.add_argument("--promo", type=float, help="Introductory monthly price")
    p.add_argument("--promo-months", type=int, default=12, help="Promo months (default: 12)")
    p.add_argument("--renewal", type=float, help="Regular monthly renewal price")
    p.add_argument("--setup", type=float, default=0.0, help="One-time setup fee")
    p.add_argument("--extra-ipv4", type=float, default=0.0, help="Extra IPv4 monthly cost")
    p.add_argument("--months", type=int, default=24, help="Horizon in months (default: 24)")
    p.add_argument("--gpu-hourly", type=float, help="Convert hourly GPU rate to 730h/mo estimate")
    args = p.parse_args()
    out = {}
    if args.promo is not None and args.renewal is not None:
        out["tco"] = calculate_tco(args.promo, args.promo_months, args.renewal, args.setup, args.extra_ipv4, args.months)
    if args.gpu_hourly is not None:
        out["gpu_730h_monthly"] = gpu_monthly_730h(args.gpu_hourly)
    if not out:
        p.print_help()
        return
    print(json.dumps(out, indent=2))
