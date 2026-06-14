from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from database import volunteers

import os

REPORT_FOLDER = "reports"

os.makedirs(
    REPORT_FOLDER,
    exist_ok=True
)


def generate_video_report(doc):

    pdf_path = os.path.join(
        REPORT_FOLDER,
        f"{doc['video_name']}.pdf"
    )

    c = canvas.Canvas(
        pdf_path,
        pagesize=letter
    )

    c.setFont(
        "Helvetica-Bold",
        18
    )

    c.drawString(
        90,
        760,
        "AI Community Road Monitoring Platform"
    )

    c.setFont(
        "Helvetica",
        14
    )

    c.drawString(
        210,
        735,
        "Video Detection Report"
    )

    c.line(
        50,
        720,
        550,
        720
    )

    c.setFont(
        "Helvetica",
        12
    )

    c.drawString(
        60,
        690,
        f"Video Name: {doc['video_name']}"
    )

    c.drawString(
        60,
        665,
        f"Location: {doc.get('location','N/A')}"
    )

    c.drawString(
        60,
        640,
        f"Potholes Detected: {doc['pothole_count']}"
    )

    c.drawString(
        60,
        615,
        f"Severity: {doc['severity']}"
    )

    c.drawString(
        60,
        590,
        f"Health Score: {doc['health_score']}/100"
    )

    c.drawString(
        60,
        565,
        f"Road Condition: {doc['road_condition']}"
    )

    c.drawString(
        60,
        540,
        f"Date: {doc['timestamp']}"
    )

    c.setFont(
        "Helvetica-Bold",
        14
    )

    c.drawString(
        50,
        490,
        "Community Volunteers"
    )

    related_volunteers = list(

        volunteers.find(

            {
                "video_name":
                doc["video_name"]
            }

        )

    )
    print("REPORT VIDEO:", doc["video_name"])
    print("VOLUNTEERS FOUND:", related_volunteers)
    y = 460

    c.setFont(
        "Helvetica",
        11
    )

    if related_volunteers:

        for person in related_volunteers:

            c.drawString(
                60,
                y,
                f"Name: {person.get('name','N/A')}"
            )

            y -= 20

            c.drawString(
                60,
                y,
                f"Email: {person.get('email','N/A')}"
            )

            y -= 20

            c.drawString(
                60,
                y,
                f"Message: {person.get('message','N/A')}"
            )

            y -= 35

    else:

        c.drawString(
            60,
            y,
            "No volunteers registered yet."
        )

    c.save()

    return pdf_path