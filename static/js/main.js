// Main JavaScript file for the Electricity Predictor application

document.addEventListener('DOMContentLoaded', function() {
    // Add any global JavaScript functionality here
    console.log('Electricity Predictor application loaded');
    
    // Form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!form.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
});

