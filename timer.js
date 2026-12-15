let time = 60;
let timerElement = document.getElementById("timer");
let quizForm = document.getElementById("quiz-form");

if (!timerElement || !quizForm) {
    console.warn("Quiz timer script skipped because required elements are missing.");
} else {
    let countdown = setInterval(function () {
        if (time <= 0) {
            clearInterval(countdown);
            alert("Time's up! Submitting the quiz.");
            quizForm.submit();
        } else {
            timerElement.textContent = time;
            time--;
        }
    }, 1000);
}
