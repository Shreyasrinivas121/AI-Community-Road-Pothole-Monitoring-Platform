from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from database import volunteers

import os

REPORT_FOLDER = "reports"

os.makedirs(
    REPORT_FOLDER,
    exist_ok=True
)


def generate_report(data):

    filename = (
        f"report_{data['image_name']}.pdf"
    )

    filepath = os.path.join(
        REPORT_FOLDER,
        filename
    )

    doc = SimpleDocTemplate(
        filepath
    )

    styles = getSampleStyleSheet()

    content = [

        Paragraph(
            "AI Community Road Monitoring Platform",
            styles["Title"]
        ),

        Paragraph(
            "Image Detection Report",
            styles["Heading2"]
        ),

        Spacer(1, 20),

        Paragraph(
            f"Image Name: {data['image_name']}",
            styles["Normal"]
        ),

        Paragraph(
            f"Location: {data.get('location','N/A')}",
            styles["Normal"]
        ),

        Paragraph(
            f"Potholes Detected: {data['pothole_count']}",
            styles["Normal"]
        ),

        Paragraph(
            f"Severity: {data['severity']}",
            styles["Normal"]
        ),

        Paragraph(
            f"Health Score: {data.get('health_score','N/A')}/100",
            styles["Normal"]
        ),

        Paragraph(
            f"Road Condition: {data.get('road_condition','N/A')}",
            styles["Normal"]
        ),

        Paragraph(
            f"Date: {data['timestamp']}",
            styles["Normal"]
        ),

                Spacer(1, 10)
    ]

    print("\n========== REPORT DEBUG ==========")

    print(
        "IMAGE NAME:",
        data["image_name"]
    )

    all_volunteers = list(
        volunteers.find({})
    )

    print(
        "TOTAL VOLUNTEERS:",
        len(all_volunteers)
    )

    print(
        "VOLUNTEERS DATA:",
        all_volunteers
    )

    related_volunteers = list(

        volunteers.find(

            {
                "image_name":
                data["image_name"]
            }

        )

    )

    print(
        "MATCHED VOLUNTEERS:",
        related_volunteers
    )

    print(
        "=================================\n"
    )

    if related_volunteers:

        for person in related_volunteers:

            content.append(

                Paragraph(

                    f"Name: {person.get('name','N/A')}",

                    styles["Normal"]

                )

            )

            content.append(

                Paragraph(

                    f"Email: {person.get('email','N/A')}",

                    styles["Normal"]

                )

            )

            content.append(

                Paragraph(

                    f"Message: {person.get('message','N/A')}",

                    styles["Normal"]

                )

            )

            content.append(
                Spacer(1, 10)
            )

    else:

        content.append(

            Paragraph(

                "No volunteers registered yet.",

                styles["Normal"]

            )

        )

    doc.build(content)

    return filepath