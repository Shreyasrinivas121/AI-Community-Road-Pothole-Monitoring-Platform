async function loadVideoStats(){

    const response =
        await fetch(
            "http://127.0.0.1:8000/video-stats"
        );

    const data =
        await response.json();

    document
    .getElementById(
        "videoCount"
    )
    .innerText =
    data.total_videos;

    document
    .getElementById(
        "videoPotholes"
    )
    .innerText =
    data.total_potholes;

    document
    .getElementById(
        "videoScore"
    )
    .innerText =
    data.average_score;

    document
    .getElementById(
        "criticalVideos"
    )
    .innerText =
    data.critical_videos;

    const ctx =
        document.getElementById(
            "videoChart"
        );

    new Chart(ctx, {

        type: "pie",

        data: {

            labels: [

                "Low",

                "Medium",

                "High"

            ],

            datasets: [

                {

                    data: [

                        data.low,

                        data.medium,

                        data.high

                    ]

                }

            ]
        }

    });

}

loadVideoStats();

async function loadLatestVideo() {

    const response =
        await fetch(
            "http://127.0.0.1:8000/latest-video"
        );

    const data =
        await response.json();

    document
        .getElementById(
            "latestVideo"
        )
        .src =
        "http://127.0.0.1:8000/" +
        data.output_video;
}

loadLatestVideo();

async function loadLatestVideo() {

    try {

        const response =
            await fetch(
                "http://127.0.0.1:8000/latest-video"
            );

        const data =
            await response.json();

        if(data.output_video){

            document
            .getElementById(
                "latestVideo"
            )
            .src =
            "http://127.0.0.1:8000/" +
            data.output_video;
        }

    }

    catch(error){

        console.error(
            "Latest video error:",
            error
        );
    }
}

loadLatestVideo();