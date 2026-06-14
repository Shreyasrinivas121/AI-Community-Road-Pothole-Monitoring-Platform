import pandas as pd

def generate_video_excel(data):

    file_name = (
        "video_detection_report.xlsx"
    )

    df = pd.DataFrame(data)

    df.to_excel(
        file_name,
        index=False
    )

    return file_name