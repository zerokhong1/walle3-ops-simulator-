"""
Build Excel workbook with scenario summary, daily KPIs, and embedded charts.
Usage:
    python simulator/build_workbook.py --base-dir .
"""

import argparse
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))


def read_csv(path: str) -> list[dict]:
    with open(path) as f:
        return list(csv.DictReader(f))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-dir", default=".")
    args = parser.parse_args()
    base = args.base_dir

    try:
        import openpyxl
        from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
        from openpyxl.utils import get_column_letter
        from openpyxl.drawing.image import Image as XLImage
    except ImportError:
        print("openpyxl not installed. Run: pip install openpyxl")
        sys.exit(1)

    wb = openpyxl.Workbook()

    HEADER_FILL = PatternFill("solid", fgColor="1F497D")
    HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
    ALT_FILL = PatternFill("solid", fgColor="DCE6F1")
    THIN = Side(style="thin", color="B0B0B0")
    BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

    def style_header(ws, row, cols):
        for col in range(1, cols + 1):
            cell = ws.cell(row=row, column=col)
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
            cell.alignment = Alignment(horizontal="center")
            cell.border = BORDER

    def auto_width(ws):
        for col in ws.columns:
            max_len = max((len(str(c.value or "")) for c in col), default=8)
            ws.column_dimensions[get_column_letter(col[0].column)].width = min(max_len + 3, 30)

    # ---- Sheet 1: Scenario Summary ----
    ws = wb.active
    ws.title = "Scenario Summary"
    summary = read_csv(os.path.join(base, "outputs", "scenario_summary.csv"))
    if summary:
        headers = list(summary[0].keys())
        for c, h in enumerate(headers, 1):
            ws.cell(row=1, column=c, value=h)
        style_header(ws, 1, len(headers))
        for r_idx, row in enumerate(summary, 2):
            fill = ALT_FILL if r_idx % 2 == 0 else None
            for c_idx, key in enumerate(headers, 1):
                cell = ws.cell(row=r_idx, column=c_idx)
                try:
                    cell.value = float(row[key])
                except ValueError:
                    cell.value = row[key]
                if fill:
                    cell.fill = fill
                cell.border = BORDER
        auto_width(ws)

    # ---- Sheet 2: Daily KPIs ----
    ws2 = wb.create_sheet("Daily KPIs")
    daily = read_csv(os.path.join(base, "data", "daily_kpis.csv"))
    if daily:
        headers = list(daily[0].keys())
        for c, h in enumerate(headers, 1):
            ws2.cell(row=1, column=c, value=h)
        style_header(ws2, 1, len(headers))
        for r_idx, row in enumerate(daily, 2):
            fill = ALT_FILL if r_idx % 2 == 0 else None
            for c_idx, key in enumerate(headers, 1):
                cell = ws2.cell(row=r_idx, column=c_idx)
                try:
                    cell.value = float(row[key])
                except ValueError:
                    cell.value = row[key]
                if fill:
                    cell.fill = fill
                cell.border = BORDER
        auto_width(ws2)

    # ---- Sheet 3: Charts ----
    ws3 = wb.create_sheet("Charts")
    chart_files = [
        "chart_ontime_success_by_scenario.png",
        "chart_avg_wait_by_scenario.png",
        "chart_cost_per_ontime_success.png",
        "chart_payback_months.png",
        "chart_peak_queue_by_scenario.png",
        "chart_hourly_ontime_hardened_vs_scaled.png",
    ]
    row_offset = 1
    for fname in chart_files:
        fpath = os.path.join(base, "outputs", fname)
        if os.path.exists(fpath):
            img = XLImage(fpath)
            img.width = 480
            img.height = 270
            ws3.add_image(img, f"A{row_offset}")
            row_offset += 20

    out_path = os.path.join(base, "model", "WALLE3_Ops_Simulator_Workbook.xlsx")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    wb.save(out_path)
    print(f"  workbook → {out_path}")
    print("\nAll done!")


if __name__ == "__main__":
    main()
