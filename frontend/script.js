const detectBtn = document.getElementById("detectBtn");
const imageInput = document.getElementById("imageInput");
const resultImage = document.getElementById("resultImage");
const alertBox = document.getElementById("alertBox");
const alertText = document.getElementById("alertText");

// Backend API URL
const API_URL = "http://127.0.0.1:5000/detect";

detectBtn.addEventListener("click", async () => {
    if (!imageInput.files.length) {
        alert("Please upload an image first");
        return;
    }

    // Reset UI
    alertText.textContent = "Processing image...";
    alertBox.className = "alert-box";
    resultImage.src = "";

    const formData = new FormData();
    formData.append("image", imageInput.files[0]);

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        // Update alert text
        alertText.textContent = data.alert_message;

        // Apply alert styles
        if (data.alert_level === "STOP") {
            alertBox.classList.add("alert-stop");
        } else if (data.alert_level === "SLOW") {
            alertBox.classList.add("alert-slow");
        } else {
            alertBox.classList.add("alert-safe");
        }

        // Show annotated image (add cache-buster)
        if (data.output_image) {
            resultImage.src = API_URL.replace("/detect", "") +
                "/" + data.output_image + "?t=" + new Date().getTime();
        }

    } catch (error) {
        console.error(error);
        alertText.textContent = "Error processing image";
        alertBox.classList.add("alert-safe");
    }
});