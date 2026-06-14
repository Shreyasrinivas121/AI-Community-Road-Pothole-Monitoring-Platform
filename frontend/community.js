const params =
new URLSearchParams(
    window.location.search
);

document.getElementById(
    "location"
).value =
params.get("location") || "";

document.getElementById(
    "image_name"
).value =
params.get("image_name") || "";

document.getElementById(
    "video_name"
).value =
params.get("video_name") || "";

async function submitVolunteer() {

    if(
    !document.getElementById(
        "shareConsent"
    ).checked
) {

    alert(
        "Please accept the consent notice."
    );

    return;
}


    const data = {

        name:
        document.getElementById(
            "name"
        ).value,

        email:
        document.getElementById(
            "email"
        ).value,

        phone:
        document.getElementById(
            "phone"
        ).value,

        location:
        document.getElementById(
            "location"
        ).value,

        image_name:
document.getElementById(
    "image_name"
).value,

video_name:
document.getElementById(
    "video_name"
).value,

        message:
        document.getElementById(
            "message"
        ).value
    };

    const response =
        await fetch(
            "http://127.0.0.1:8000/volunteer",
            {
                method: "POST",
                headers: {
                    "Content-Type":
                    "application/json"
                },
                body:
                JSON.stringify(data)
            }
        );

    const result =
        await response.json();

    document
    .getElementById(
        "status"
    )
    .innerHTML =

    `<div class="alert alert-success">
    ${result.message}
    </div>`;
}

document
.getElementById(
    "submitBtn"
)
.addEventListener(
    "click",
    submitVolunteer
);