from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from database import collection
from detect import detect_potholes
from report import generate_report

import shutil
import os
from datetime import datetime
from webcam import start_webcam
from export_excel import generate_excel

from video_detect import detect_video
from export_video_excel import generate_video_excel
from video_report import generate_video_report
from pydantic import BaseModel

from database import (
    collection,
    volunteers,
    success_stories
)

import os
import shutil
from fastapi import UploadFile, File, Form
from datetime import datetime

app = FastAPI()

# -------------------------
# CORS
# -------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Folders
# -------------------------
UPLOAD_FOLDER = "static/uploads"
OUTPUT_FOLDER = "static/outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs("reports", exist_ok=True)

# -------------------------
# Static Files
# -------------------------
app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

app.mount(
    "/reports",
    StaticFiles(directory="reports"),
    name="reports"
)

# -------------------------
# Severity Function
# -------------------------
def get_severity(count):

    if count <= 2:
        return "Low"

    elif count <= 5:
        return "Medium"

    else:
        return "High"

def get_health_score(count):

    score = max(
        0,
        100 - (count * 10)
    )

    return score


def get_condition(score):

    if score >= 90:
        return "Excellent"

    elif score >= 70:
        return "Good"

    elif score >= 50:
        return "Moderate"

    elif score >= 30:
        return "Poor"

    else:
        return "Critical"
    
# -------------------------
# Home Route
# -------------------------
@app.get("/")
def home():

    return {
        "message": "Pothole Detection API Running"
    }


# -------------------------
# Detection Route
# -------------------------
@app.post("/detect/")
async def detect(
    file: UploadFile = File(...),
    location: str = Form("") 
):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    output_path, pothole_count = detect_potholes(
        file_path
    )

    severity = get_severity(
        pothole_count
    )
    
    health_score = get_health_score(
    pothole_count
)

    road_condition = get_condition(
    health_score
)

    document = {

    "image_name": file.filename,

    "location": location,

    "original_image": file_path,

    "output_image": output_path,

    "pothole_count": pothole_count,

    "severity": severity,

    "health_score": health_score,

    "road_condition": road_condition,

    "timestamp": datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )
}

    print(
        "Document to save:",
        document
    )

    result = collection.insert_one(
        document
    )

    print(
        "Saved to MongoDB:",
        result.inserted_id
    )

    return {

        "output_image": output_path,

        "potholes_detected": pothole_count,

        "severity": severity,
        
        "health_score": health_score,

        "road_condition": road_condition
    }


# -------------------------
# History Route
# -------------------------
@app.get("/history")
def history():

    data = list(

        collection.find(

            {},

            {

                "_id": 0,

                "image_name": 1,

                "location": 1,

                "original_image": 1,

                "output_image": 1,

                "pothole_count": 1,

                "severity": 1,

                "health_score": 1,

                "road_condition": 1,

                "timestamp": 1
            }
        )
    )

    return data


# -------------------------
# Statistics Route
# -------------------------
@app.get("/stats")
def get_stats():

    data = list(
        collection.find()
    )

    total_images = len(data)

    total_potholes = sum(

        doc.get(
            "pothole_count",
            0
        )

        for doc in data
    )

    average = 0

    if total_images > 0:

        average = round(

            total_potholes /
            total_images,

            2
        )

    return {

        "total_images":
            total_images,

        "total_potholes":
            total_potholes,

        "average_potholes":
            average
    }


# -------------------------
# Severity Statistics
# -------------------------
@app.get("/severity-stats")
def severity_stats():

    data = list(
        collection.find()
    )

    low = 0
    medium = 0
    high = 0

    for item in data:

        severity = item.get(
            "severity",
            "Low"
        )

        if severity == "Low":

            low += 1

        elif severity == "Medium":

            medium += 1

        else:

            high += 1

    return {

        "low": low,

        "medium": medium,

        "high": high
    }


# -------------------------
# PDF Report Route
# -------------------------
@app.get("/report/{image_name}")
def download_report(image_name):

    doc = collection.find_one(
        {
            "image_name": image_name
        }
    )

    if not doc:

        return {
            "error": "Record not found"
        }

    pdf_path = generate_report(
        doc
    )

    return FileResponse(
        pdf_path,
        media_type="application/pdf",
        filename=os.path.basename(
            pdf_path
        )
    )
@app.get("/start-camera")
def camera():

    start_webcam()

    return {
        "message":
        "Camera Started"
    }
    
@app.get("/export-excel")
def export_excel():

    data = list(
        collection.find(
            {},
            {"_id": 0}
        )
    )

    excel_file = generate_excel(
        data
    )

    return FileResponse(
        excel_file,
        media_type=
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename=
        "pothole_detection_report.xlsx"
    )
    
@app.get("/admin-stats")
def admin_stats():

    data = list(
        collection.find()
    )

    total_images = len(data)

    total_potholes = sum(
        item.get(
            "pothole_count",
            0
        )
        for item in data
    )

    total_score = sum(
        item.get(
            "health_score",
            0
        )
        for item in data
    )

    average_score = 0

    if total_images > 0:

        average_score = round(
            total_score /
            total_images,
            2
        )

    critical_roads = sum(
        1
        for item in data
        if item.get(
            "road_condition"
        ) == "Critical"
    )

    return {

        "total_images":
            total_images,

        "total_potholes":
            total_potholes,

        "average_score":
            average_score,

        "critical_roads":
            critical_roads
    }
@app.post("/detect-video/")
async def detect(
    file: UploadFile = File(...),
    location: str = Form("") 
):

    video_folder = "static/video_uploads"

    os.makedirs(
        video_folder,
        exist_ok=True
    )

    video_path = os.path.join(
        video_folder,
        file.filename
    )

    with open(
        video_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    output_video, potholes = detect_video(
        video_path
    )

    severity = get_severity(
        potholes
    )

    health_score = get_health_score(
        potholes
    )

    road_condition = get_condition(
        health_score
    )

    document = {

    "type": "video",

    "video_name": file.filename,

    "location": location,

    "input_video": video_path,

    "output_video": output_video,

    "pothole_count": potholes,

    "severity": severity,

    "health_score": health_score,

    "road_condition": road_condition,

    "timestamp": datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )
 }
    print("VIDEO LOCATION:", location)
    collection.insert_one(
        document
    )

    return {

        "output_video": output_video,

        "potholes": potholes,

        "severity": severity,

        "health_score": health_score,

        "road_condition": road_condition
    }

@app.get("/latest-video")
def latest_video():

    video = collection.find_one(
        {"type": "video"},
        sort=[("timestamp", -1)]
    )

    if not video:

        return {
            "output_video": ""
        }

    return {
        "output_video":
        video["output_video"]
    }
        
@app.get("/video-stats")
def video_stats():

    videos = list(
        collection.find(
            {"type": "video"}
        )
    )

    total_videos = len(videos)

    total_potholes = sum(
        v.get("pothole_count", 0)
        for v in videos
    )

    total_score = sum(
        v.get("health_score", 0)
        for v in videos
    )

    average_score = 0

    if total_videos > 0:
        average_score = round(
            total_score / total_videos,
            2
        )

    critical_videos = sum(
        1
        for v in videos
        if v.get("road_condition") == "Critical"
    )

    low = 0
    medium = 0
    high = 0

    for v in videos:

        if v.get("severity") == "Low":
            low += 1

        elif v.get("severity") == "Medium":
            medium += 1

        else:
            high += 1

    return {

        "total_videos": total_videos,

        "total_potholes": total_potholes,

        "average_score": average_score,

        "critical_videos": critical_videos,

        "low": low,

        "medium": medium,

        "high": high
    }
class Volunteer(BaseModel):

    name: str
    email: str
    phone: str

    location: str

    image_name: str = ""

    video_name: str = ""

    message: str
    
volunteers = collection["volunteers"]   
success_stories = collection["success_stories"] 
@app.get("/latest-video")
def latest_video():

    video = collection.find_one(
        {"type": "video"},
        sort=[("timestamp", -1)]
    )

    if not video:
        return {
            "output_video": ""
        }

    return {
        "output_video":
        video["output_video"]
    }
    
@app.get("/video-history")
def video_history():

    videos = list(
        collection.find(
            {"type": "video"},
            {"_id": 0}
        )
    )

    return videos    

@app.get("/video-report/{video_name}")
def video_report(video_name):

    doc = collection.find_one(
        {
            "video_name": video_name
        }
    )

    if not doc:

        return {
            "error": "Video not found"
        }

    pdf_path = generate_video_report(
        doc
    )

    return FileResponse(
        pdf_path,
        media_type="application/pdf",
        filename=os.path.basename(
            pdf_path
        )
    )
    
@app.get("/export-video-excel")
def export_video_excel():

    data = list(

        collection.find(

            {"type": "video"},

            {"_id": 0}

        )
    )

    excel_file = generate_video_excel(
        data
    )

    return FileResponse(

        excel_file,

        media_type=
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",

        filename=
        "video_detection_report.xlsx"
    )    
    
@app.post("/volunteer")
def volunteer(data: Volunteer):

    volunteers.insert_one({

        "name": data.name,

        "email": data.email,

        "phone": data.phone,

        "location": data.location,
        
        "image_name": data.image_name,

    "video_name": data.video_name,

        "message": data.message,

        "timestamp":
        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    })

    return {
        "message":
        "Thank you for volunteering!"
    }
    
@app.delete("/delete-image/{image_name}")
def delete_image(image_name: str):

    collection.delete_one(
        {"image_name": image_name}
    )

    return {
        "message": "Deleted Successfully"
    }
    
@app.delete("/delete-video/{video_name}")
def delete_video(video_name: str):

    collection.delete_one(
        {
            "type": "video",
            "video_name": video_name
        }
    )

    return {
        "message": "Deleted Successfully"
    }  
    
@app.post("/upload-success-story")
async def upload_success_story(

    volunteer_name: str = Form(...),

    location: str = Form(...),

    feedback: str = Form(...),

    before_image: UploadFile = File(...),

    after_image: UploadFile = File(...)

):

    folder = "static/success_stories"

    os.makedirs(
        folder,
        exist_ok=True
    )

    before_path = os.path.join(
        folder,
        before_image.filename
    )

    after_path = os.path.join(
        folder,
        after_image.filename
    )

    with open(
        before_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            before_image.file,
            buffer
        )

    with open(
        after_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            after_image.file,
            buffer
        )

    success_stories.insert_one({

        "volunteer_name":
        volunteer_name,

        "location":
        location,

        "feedback":
        feedback,

        "before_image":
        before_path,

        "after_image":
        after_path,

        "timestamp":
        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    })

    return {

        "message":
        "Success story uploaded successfully"

    }  
    
@app.get("/success-stories")
def get_success_stories():

    stories = list(

        success_stories.find(

            {},

            {"_id": 0}

        )

    )

    return stories   

@app.get("/community-stats")
def community_stats():

    volunteer_count = \
        volunteers.count_documents({})

    stories_count = \
        success_stories.count_documents({})

    locations = success_stories.distinct(
        "location"
    )

    roads_improved = len(
        locations
    )

    return {

        "volunteers":
        volunteer_count,

        "stories":
        stories_count,

        "roads_improved":
        roads_improved

    }         