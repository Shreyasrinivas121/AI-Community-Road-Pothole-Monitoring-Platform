 /*
--------------------------------
IMAGE DETECTION
--------------------------------
*/

document
.getElementById(
    "detectBtn"
)
.addEventListener(
    "click",
    uploadImage
);

async function uploadImage() {

    try {

        const fileInput =
            document.getElementById(
                "imageFile"
            );

        const file =
            fileInput.files[0];

        if (!file) {

            alert(
                "Please select an image"
            );

            return;
        }

        const formData =
            new FormData();

        formData.append(
            "file",
            file
        );

        formData.append(
            "location",
            document.getElementById(
                "location"
            ).value
        );

        document
        .getElementById(
            "result"
        )
        .innerHTML =

        "<h4>Processing image...</h4>";

        const response =
            await fetch(
                "http://127.0.0.1:8000/detect/",
                {
                    method: "POST",
                    body: formData
                }
            );

        const data =
            await response.json();

        document
        .getElementById(
            "result"
        )
        .innerHTML = `

<div class="alert alert-success">

✅ Image processed successfully

</div>

<img
src="http://127.0.0.1:8000/${data.output_image}?t=${new Date().getTime()}"
width="100%"
class="img-fluid rounded shadow">

`;

    }

    catch(error) {

        console.error(error);

        document
        .getElementById(
            "result"
        )
        .innerHTML =

        "<h4 style='color:red;'>Error processing image</h4>";
    }
}

/*
--------------------------------
LIVE CAMERA
--------------------------------
*/

const cameraBtn =
    document.getElementById(
        "cameraBtn"
    );

if (cameraBtn) {

    cameraBtn.addEventListener(
        "click",
        startCamera
    );
}

async function startCamera() {

    try {

        const response =
            await fetch(
                "http://127.0.0.1:8000/start-camera"
            );

        const data =
            await response.json();

        alert(
            data.message
        );

    }

    catch(error) {

        console.error(error);
    }
}

/*
--------------------------------
VIDEO DETECTION
--------------------------------
*/

document
.getElementById(
    "videoBtn"
)
.addEventListener(
    "click",
    uploadVideo
);

async function uploadVideo() {

    try {

        const file =
            document
            .getElementById(
                "videoFile"
            )
            .files[0];

        if (!file) {

            alert(
                "Select a video first"
            );

            return;
        }

        const formData =
            new FormData();

        formData.append(
            "file",
            file
        );

        formData.append(
            "location",
            document.getElementById(
                "location"
            ).value
        );

        console.log(
    "Video Location:",
    document.getElementById(
        "location"
    ).value
);
        document
        .getElementById(
            "videoResult"
        )
        .innerHTML =

        "<h4>Processing video...</h4>";

        const response =
            await fetch(
                "http://127.0.0.1:8000/detect-video/",
                {
                    method: "POST",
                    body: formData
                }
            );

        const data =
            await response.json();

        console.log(data);

        document
        .getElementById(
            "videoResult"
        )
        .innerHTML = `

<div class="alert alert-success">

✅ Video processed successfully

</div>

<p>

View complete results in:

<b>Video Dashboard</b>

or

<b>Video History</b>

</p>

<a
href="video_dashboard.html"
class="btn btn-warning me-2">

Video Dashboard

</a>

<a
href="video_history.html"
class="btn btn-primary">

Video History

</a>

`;

    }

    catch(error) {

        console.error(
            "VIDEO ERROR:",
            error
        );

        document
        .getElementById(
            "videoResult"
        )
        .innerHTML =

        "<h4 style='color:red;'>Video Upload Failed</h4>";
    }
}