# SPDX-License-Identifier: Apache-2.0
"""Compare fee components for a single document without storing any case details."""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from decimal import Decimal

ITEMS = {
    "document": ("Issuing the document", "استخراج الوثيقة"),
    "copies": ("Extra copies", "النسخ الإضافية"),
    "translation": ("Translation", "الترجمة"),
    "origin_authentication": ("Authentication in the issuing country", "التصديق ببلد الإصدار"),
    "outbound": ("Sending the document", "إرسال الوثيقة"),
    "destination_legalisation": ("Legalisation for the destination", "التصديق لبلد الاستخدام"),
    "service": ("Handling or service fee", "بدل الخدمة"),
    "return": ("Return delivery", "تكلفة الإرجاع"),
    "other": ("Other charges and taxes", "الرسوم والضرائب الأخرى"),
}
CURRENCIES = {"EUR", "USD", "GBP", "TRY", "CAD", "AUD", "AED", "SAR", "SYP"}
DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹٫", "01234567890123456789.")
UNPRICED = ("included", "not_needed", "unknown")
EXAMPLE = {
    "document": "USD 100", "translation": "USD 20", "origin_authentication": "USD 25",
    "copies": "not_needed", "outbound": "USD 55", "destination_legalisation": "EUR 32",
    "service": "unknown", "return": "unknown", "other": "unknown",
}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Repeated item")
        result[key] = value
    return result


def read(raw):
    if len(raw) > 2048:
        raise ValueError("Oversized input")
    obj = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)
    if type(obj) is not dict or not obj or set(obj) - ITEMS.keys():
        raise ValueError("Unknown format")
    return obj


def review(data):
    if type(data) is not dict or not data or set(data) - ITEMS.keys():
        raise ValueError("Unknown field")
    subtotals = defaultdict(Decimal)
    items = {state: [] for state in UNPRICED}
    for key in ITEMS:
        value = data.get(key, "unknown")
        if type(value) is not str:
            raise ValueError("Expected category or price")
        if value in UNPRICED:
            items[value].append(key)
            continue
        value = value.translate(DIGITS)
        match = re.fullmatch(r"([A-Z]{3}) (0|[1-9][0-9]{0,9})(\.[0-9]{1,2})?", value)
        if not match or match[1] not in CURRENCIES:
            raise ValueError("Invalid price or currency")
        subtotals[match[1]] += Decimal(value[4:])
    if items["included"] and not subtotals:
        raise ValueError("No bundle price supplied")
    return {
        "known_subtotals": {k: format(v, ".2f") for k, v in sorted(subtotals.items())},
        **items,
        "converted": False,
        "binding_quote": False,
    }


def render(result):
    print("Known amounts by currency  /  المبالغ المعروفة حسب العملة")
    for currency, amount in result["known_subtotals"].items():
        print(f"  {currency} {amount}")
    if not result["known_subtotals"]:
        print("  No amount supplied  /  ما في مبلغ محدد")
    for state, title in (
        ("unknown", "Ask about  /  اسأل عن"),
        ("included", "Marked as included by you  /  حسب اختيارك، مشمول بالسعر"),
        ("not_needed", "Marked unnecessary by you  /  حسب اختيارك، ما في داعي لهالبند"),
    ):
        if result[state]:
            print(title)
            for key in result[state]:
                print("  • " + "  /  ".join(ITEMS[key]))
    print("Estimate only. No currency conversion.  /  تقدير فقط، من دون تحويل عملات.")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if args not in (["--example"], ["--stdin"], ["--template"]):
        raise SystemExit("Use --example, --template or --stdin. Do not enter personal information.")
    if args == ["--template"]:
        print(json.dumps({key: "unknown" for key in ITEMS}, indent=2))
        return
    try:
        obj = EXAMPLE if args == ["--example"] else read(sys.stdin.buffer.read(2049))
        render(review(obj))
    except (ValueError, RecursionError, TypeError):
        raise SystemExit("Invalid fee data. Use --template and one entry per item.\nراجع صيغة المبالغ، واكتب كل بند مرة واحدة بدون معلومات شخصية.") from None


if __name__ == "__main__":
    main()
