"""Сохранение проверенных данных агента в настоящий файл Excel."""

from pathlib import Path
from tempfile import NamedTemporaryFile

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

from models import BudgetReport


def save_budget(report: BudgetReport, path: Path) -> Path:
    path = Path(path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Бюджет"
    sheet.append(["Бюджет", report.period])
    sheet.append(["Валюта", "Российский рубль (RUB)"])
    sheet.append(
        ["Пустая сумма — требуется уточнение; итог учитывает заполненные суммы."]
    )
    sheet.merge_cells("A3:D3")
    sheet.append(["Категория", "Статья расходов", "Сумма, ₽", "Комментарий"])

    for item in report.items:
        sheet.append(
            [
                item.category,
                item.name,
                float(item.amount) if item.amount is not None else None,
                item.note or ("Уточните сумму" if item.amount is None else ""),
            ]
        )

    last = sheet.max_row
    sheet.append(["Итого по заполненным суммам", None, f"=SUM(C5:C{last})"])
    total_row = sheet.max_row
    sheet.append(["Статей без суммы", None, f"=COUNTBLANK(C5:C{last})"])

    for row in sheet:
        for cell in row:
            # Текст модели всегда остаётся текстом, даже если начинается с '='.
            if isinstance(cell.value, str) and cell.coordinate not in {
                f"C{total_row}",
                f"C{total_row + 1}",
            }:
                cell.data_type = "s"
            cell.font = Font(name="Calibri", size=11)
            cell.alignment = Alignment(vertical="center", wrap_text=True)
    for row_num in (4, total_row):
        for cell in sheet[row_num]:
            cell.font = Font(name="Calibri", size=11, bold=True)
            cell.fill = PatternFill("solid", fgColor="E8EDF2")
    sheet["A1"].font = Font(name="Calibri", size=14, bold=True)
    for row_num in range(5, total_row + 1):
        sheet.cell(row_num, 3).number_format = '#,##0.00 "₽"'
    for row_num in range(5, last + 1):
        sheet.cell(row_num, 3).font = Font(name="Calibri", size=11, color="0000FF")
        if sheet.cell(row_num, 3).value is None:
            sheet.cell(row_num, 3).fill = PatternFill("solid", fgColor="FFF2CC")
    for column, width in {"A": 32, "B": 42, "C": 22, "D": 65}.items():
        sheet.column_dimensions[column].width = width
    sheet.freeze_panes = "C5"
    sheet.auto_filter.ref = f"A4:D{last}"
    validation = DataValidation(
        type="decimal", operator="greaterThanOrEqual", formula1=0, allow_blank=True
    )
    validation.showErrorMessage = True
    validation.errorTitle = "Некорректная сумма"
    validation.error = "Введите число не меньше нуля."
    sheet.add_data_validation(validation)
    validation.add(f"C5:C{last}")
    sheet.print_title_rows = "1:4"
    sheet.print_options.horizontalCentered = True
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.paperSize = sheet.PAPERSIZE_A4
    sheet.page_setup.fitToWidth = 1
    sheet.page_setup.fitToHeight = 0
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.print_area = sheet.dimensions

    # Заменяем предыдущий отчёт только после успешного сохранения нового.
    with NamedTemporaryFile(dir=path.parent, suffix=".xlsx", delete=False) as temporary:
        temporary_path = Path(temporary.name)
    try:
        workbook.save(temporary_path)
        temporary_path.replace(path)
    finally:
        temporary_path.unlink(missing_ok=True)
        workbook.close()
    return path
