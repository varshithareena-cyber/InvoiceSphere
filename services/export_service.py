from io import BytesIO
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment


def create_excel(data, headers, filename="Report"):

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = filename

    # Header Style
    header_fill = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid"
    )

    header_font = Font(
        bold=True,
        color="FFFFFF"
    )

    # Write Headers
    for col_num, header in enumerate(headers, 1):

        cell = sheet.cell(row=1, column=col_num)

        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")

    # Write Data
    for row_num, row in enumerate(data, 2):

        for col_num, value in enumerate(row, 1):

            sheet.cell(
                row=row_num,
                column=col_num
            ).value = value

    # Auto Width
    for column in sheet.columns:

        length = max(len(str(cell.value)) if cell.value else 0 for cell in column)

        sheet.column_dimensions[column[0].column_letter].width = length + 5

    output = BytesIO()

    workbook.save(output)

    output.seek(0)

    return output