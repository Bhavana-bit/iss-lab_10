// Function 1: Show an alert on Home Page
document.addEventListener("DOMContentLoaded", function() {
    if (window.location.pathname === "/") {
        alert("Welcome to my personal website!");
    }
});

// Function 2: Change Background Color on Click (Hobbies Page)
document.addEventListener("DOMContentLoaded", function() {
    if (window.location.pathname === "/hobbies") {
        document.body.addEventListener("click", function() {
            document.body.style.backgroundColor = 
                document.body.style.backgroundColor === "lightblue" ? "white" : "lightblue";
        });
    }
});
