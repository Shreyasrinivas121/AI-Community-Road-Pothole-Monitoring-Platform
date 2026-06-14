from openpyxl import Workbook
import os

EXPORT_FOLDER = "exports"

os.makedirs(
    EXPORT_FOLDER,
    exist_ok=True
)

def generate_excel(data):

    wb = Workbook()

    ws = wb.active

    ws.title = "Pothole Report"

    headers = [

        "Image Name",

        "Potholes",

        "Severity",

        "Health Score",

        "Road Condition",

        "Timestamp"

    ]

    ws.append(headers)

    for item in data:

        ws.append([

            item.get(
                "image_name",
                ""
            ),

            item.get(
                "pothole_count",
                0
            ),

            item.get(
                "severity",
                ""
            ),

            item.get(
                "health_score",
                ""
            ),

            item.get(
                "road_condition",
                ""
            ),

            item.get(
                "timestamp",
                ""
            )

        ])

    filepath = os.path.join(
        EXPORT_FOLDER,
        "pothole_detection_report.xlsx"
    )

    wb.save(filepath)

    return filepath