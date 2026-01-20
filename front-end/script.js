async function uploadVideo() {
  const video = document.getElementById("videoInput").files[0];

  if (!video) {
    alert("Please select a video");
    return;
  }

  const formData = new FormData();
  formData.append("video", video);

  const response = await fetch("http://localhost:8000/upload-video", {
    method: "POST",
    body: formData
  });

  const data = await response.json();
  alert(data.message);
}
