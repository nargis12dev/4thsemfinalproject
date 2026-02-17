console.log("Crime Management System Loaded");

// Simple confirmation before form submit
document.addEventListener("DOMContentLoaded", function() {
    let forms = document.querySelectorAll("form");
    
    forms.forEach(form => {
        form.addEventListener("submit", function() {
            alert("Form submitted successfully!");
        });
    });
});
