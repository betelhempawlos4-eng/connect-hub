document.addEventListener("DOMContentLoaded", () => {
    // Display selected image filename
    const imageInput = document.getElementById("post-image");
    const imageName = document.getElementById("image-name");

    if (imageInput && imageName) {
        imageInput.addEventListener("change", () => {
            imageName.textContent = imageInput.files.length
                ? "Selected: " + imageInput.files[0].name
                : "";
        });
    }

    // Automatically hide success messages
    document.querySelectorAll(".message").forEach(message => {
        setTimeout(() => {
            message.style.transition = "opacity .4s";
            message.style.opacity = "0";
            setTimeout(() => message.remove(), 400);
        }, 4500);
    });

    // Prevent accidental empty post submissions
    document.querySelectorAll('form[action*="post/create"]').forEach(form => {
        form.addEventListener("submit", event => {
            const content = form.querySelector("textarea");
            const image = form.querySelector('input[type="file"]');

            if ((!content || !content.value.trim()) &&
                (!image || !image.files.length)) {
                event.preventDefault();
                alert("Write something or select an image before publishing.");
            }
        });
    });
});
