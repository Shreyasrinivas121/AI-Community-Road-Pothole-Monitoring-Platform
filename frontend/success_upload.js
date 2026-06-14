document
.getElementById(
    "uploadBtn"
)
.addEventListener(
    "click",
    uploadStory
);

async function uploadStory() {

    const beforeFile =
        document
        .getElementById(
            "beforeImage"
        )
        .files[0];

    const afterFile =
        document
        .getElementById(
            "afterImage"
        )
        .files[0];

    if(
        !beforeFile ||
        !afterFile
    ) {

        alert(
            "Please select both images"
        );

        return;
    }

    const formData =
        new FormData();

    formData.append(
        "volunteer_name",
        document.getElementById(
            "volunteerName"
        ).value
    );

    formData.append(
        "location",
        document.getElementById(
            "location"
        ).value
    );

    formData.append(
        "feedback",
        document.getElementById(
            "feedback"
        ).value
    );

    formData.append(
        "before_image",
        beforeFile
    );

    formData.append(
        "after_image",
        afterFile
    );

    const response =
        await fetch(
            "http://127.0.0.1:8000/upload-success-story",
            {
                method: "POST",
                body: formData
            }
        );

    const data =
        await response.json();

    document
    .getElementById(
        "status"
    )
    .innerHTML =

    `<div class="alert alert-success">
        ${data.message}
    </div>`;
}