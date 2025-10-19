window.addEventListener('DOMContentLoaded', (event) => {
            const alerts = document.querySelectorAll('.floating-alert');
            alerts.forEach(alert => {
                setTimeout(() => {
                    alert.classList.add('fade');
                    setTimeout(() => {
                        alert.remove();
                    }, 500);
                }, 5000);
            });
            
            // Simple client-side validation
            document.getElementById('emailForm').addEventListener('submit', function(e) {
                const message = document.getElementById('message').value;
                if (message.length < 10) {
                    e.preventDefault();
                    alert('Message should be at least 10 characters long');
                }
            });
        });

 function previewImage(event) {
            const imagePreview = document.getElementById('imagePreview');
            const file = event.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function(e) {
                    imagePreview.src = e.target.result;
                    imagePreview.style.display = 'block';
                }
                reader.readAsDataURL(file);
            } else {
                imagePreview.style.display = 'none';
            }
        }