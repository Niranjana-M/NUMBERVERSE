/* =================================
   NUMBERVERSE - INTERACTIVE EFFECTS
================================= */

// 1. Live Word and Character Counter

const textInput = document.getElementById("textInput");

if (textInput) {

    function updateCounter() {

        const text = textInput.value;

        const words = text.trim() === ""
            ? []
            : text.trim().split(/\s+/);

        const characters = text.length;

        const noSpaces = text.replace(/\s/g, "").length;

        document.getElementById("liveWords").textContent = words.length;

        document.getElementById("liveCharacters").textContent = characters;

        document.getElementById("liveNoSpaces").textContent = noSpaces;
    }

    textInput.addEventListener("input", updateCounter);

    updateCounter();
}


// 2. Show Uploaded File Name

const fileInput = document.getElementById("fileInput");

if (fileInput) {

    fileInput.addEventListener("change", function () {

        const fileName = this.files.length
            ? this.files[0].name
            : "No file selected";

        const fileLabel = document.querySelector(".word-upload label");

        fileLabel.textContent = "📁 " + fileName;
    });
}


// 3. 3D Mouse Tilt Effect

const featureCards = document.querySelectorAll(".nv-feature-card");

featureCards.forEach(card => {

    card.addEventListener("mousemove", function (event) {

        const rect = card.getBoundingClientRect();

        const x = event.clientX - rect.left;

        const y = event.clientY - rect.top;

        const centerX = rect.width / 2;

        const centerY = rect.height / 2;

        const rotateX = (centerY - y) / 20;

        const rotateY = (x - centerX) / 20;

        card.style.transform =
            `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-8px)`;
    });

    card.addEventListener("mouseleave", function () {

        card.style.transform = "";
    });
});


// 4. Button Click Animation

const buttons = document.querySelectorAll("button, .nv-primary-button");

buttons.forEach(button => {

    button.addEventListener("click", function () {

        this.style.transform = "scale(0.96)";

        setTimeout(() => {

            this.style.transform = "";

        }, 150);
    });
});


// 5. Smooth Page Entrance

document.addEventListener("DOMContentLoaded", function () {

    document.body.classList.add("page-loaded");

});


// 6. Animated Number Statistics

const resultNumbers = document.querySelectorAll(".result-box h3");

resultNumbers.forEach(number => {

    const target = parseInt(number.textContent);

    if (isNaN(target) || target === 0) return;

    let current = 0;

    const duration = 700;

    const increment = Math.max(1, Math.ceil(target / (duration / 16)));

    const timer = setInterval(() => {

        current += increment;

        if (current >= target) {

            current = target;

            clearInterval(timer);
        }

        number.textContent = current;

    }, 16);
});