// Live image preview for all Story image fields in Django admin

(function() {
    function previewImage(input, previewDiv) {
        if (input.files && input.files[0]) {
            var reader = new FileReader();
            reader.onload = function(e) {
                previewDiv.innerHTML = '<img src="' + e.target.result + '" style="max-height:350px; max-width:100%; object-fit:contain; display:block; margin:10px 0; border-radius:10px; box-shadow:0 2px 8px rgba(0,0,0,0.15);" />';
            };
            reader.readAsDataURL(input.files[0]);
        } else {
            previewDiv.innerHTML = 'No Image';
        }
    }

    document.addEventListener('DOMContentLoaded', function() {
        // Find all file inputs with a data-preview-target attribute
        var inputs = document.querySelectorAll('input[type="file"][data-preview-target]');
        inputs.forEach(function(input) {
            var previewName = input.getAttribute('data-preview-target');
            // Try to find the preview element by name (readonly field)
            var previewDiv = null;
            // Try by id first
            previewDiv = document.getElementById(previewName);
            // If not found, try by name (for admin readonly fields)
            if (!previewDiv) {
                previewDiv = document.querySelector('[name="' + previewName + '"]');
            }
            // If still not found, create a div after the input
            if (!previewDiv) {
                previewDiv = document.createElement('div');
                previewDiv.id = previewName;
                previewDiv.style.marginTop = '5px';
                input.parentNode.appendChild(previewDiv);
            }
            // Show preview if already has a value (for edit page)
            if (input.files && input.files[0]) {
                previewImage(input, previewDiv);
            }
            input.addEventListener('change', function() {
                previewImage(input, previewDiv);
            });
        });
    });
})();
