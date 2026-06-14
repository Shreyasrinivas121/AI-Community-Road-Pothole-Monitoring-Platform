async function loadVideoHistory() {

    const response =
        await fetch(
            "http://127.0.0.1:8000/video-history"
        );

    const data =
        await response.json();

    const container =
        document.getElementById(
            "historyContainer"
        );

    container.innerHTML = "";

    data.reverse().forEach(video => {

        container.innerHTML += `

<div class="card shadow mb-4">

<div class="card-body">

<h4>
${video.video_name}
</h4>

<div class="row">

<div class="col-md-6">

<h5>
Original Video
</h5>

<video
controls
width="100%">

<source
src="http://127.0.0.1:8000/${video.input_video}"
type="video/mp4">

</video>

</div>

<div class="col-md-6">

<h5>
Processed Video
</h5>

<video
controls
width="100%">

<source
src="http://127.0.0.1:8000/${video.output_video}"
type="video/mp4">

</video>

</div>

</div>

<hr>

<p>
<b>Location:</b>
${video.location || "Not Available"}
</p>
 
<p>
<b>Potholes:</b>
${video.pothole_count}
</p>

<p>
<b>Severity:</b>
${video.severity}
</p>

<p>
<b>Health Score:</b>
${video.health_score}
</p>

<p>
<b>Road Condition:</b>
${video.road_condition}
</p>

<p>
<b>Timestamp:</b>
${video.timestamp}
</p>

<a
href="http://127.0.0.1:8000/video-report/${video.video_name}"
class="btn btn-danger me-2">

Download PDF

</a>

<a
href="volunteer_form.html?location=${encodeURIComponent(video.location || '')}&video_name=${encodeURIComponent(video.video_name || '')}"
class="btn btn-primary me-2">

🤝 Want To Help

</a>

<button
class="btn btn-dark"
onclick="deleteVideo('${video.video_name}')">

Delete

</button>

</div>

</div>

`;
    });
}

loadVideoHistory();

async function deleteVideo(videoName) {

    if(
        !confirm(
            "Delete this video?"
        )
    ) {
        return;
    }

    await fetch(
        `http://127.0.0.1:8000/delete-video/${videoName}`,
        {
            method: "DELETE"
        }
    );

    loadVideoHistory();
}