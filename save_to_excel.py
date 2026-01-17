# save_to_excel.py
import openpyxl

def save_results_to_excel(results, system_info, filename="algorithm_benchmark.xlsx"):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Benchmark Results"

    ws.append(["Algorithm", "Dataset Size", "Time (ms)"])

    for algorithm, size, time_taken in results:
        ws.append([algorithm, size, time_taken])

    ws2 = wb.create_sheet("System Info")
    for key, value in system_info.items():
        ws2.append([key, value])

    # Auto column width
    for wsx in [ws, ws2]:
        for col in wsx.columns:
            max_length = 0
            col_letter = col[0].column_letter
            for cell in col:
                try:
                    max_length = max(max_length, len(str(cell.value)))
                except:
                    pass
            wsx.column_dimensions[col_letter].width = max_length + 2

    wb.save(filename)
    print(f"\n✅ Results successfully saved to '{filename}'")
