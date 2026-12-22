// Listeners are delegated to document, so they are registered right away:
// the widget also works when this script is injected after DOMContentLoaded
// (htmx swaps, dynamic loading). The IIFE keeps helpers out of the global
// scope, where they would clash with image-uploader-inline.js.
(function(){
  let draggingWidget = null;

  function changeImagePreview(root, input) {
    if (!input) {
      input = root.querySelector('input[type=file]');
    }

    const [file] = input.files;
    const url = URL.createObjectURL(file);
    root.classList.remove('empty');

    const checkbox = root.querySelector('input[type="checkbox"]');
    if (checkbox) {
      checkbox.checked = false;
    }

    const previewImage = root.querySelector('.iuw-image-preview img');
    if (!previewImage) {
      const previewRoot = root.querySelector('.iuw-image-preview');

      const img = document.createElement('img');
      img.src = url;
      previewRoot.appendChild(img);
      return;
    }
    // Release the replaced preview's object URL.
    if (previewImage.src.startsWith('blob:')) {
      URL.revokeObjectURL(previewImage.src);
    }
    previewImage.src = url;
  }

  document.addEventListener('change', function(evt) {
    const { target } = evt;
    const root = target.closest('.iuw-root');
    if (!root) { return; }

    const input = root.querySelector('input[type="file"]');
    if (!input.files.length) { return; }

    changeImagePreview(root, input);
  });

  function handleEmptyMarkerClick(emptyMarker) {
    const root = emptyMarker.closest('.iuw-root');
    if (!root) { return; }

    root.querySelector('input[type="file"]').click();
  }

  function handlePreviewImage(previewItem) {
    let image = previewItem.querySelector('img');
    if (!image) {
        return;
    }
    image = image.cloneNode(true);
    IUWPreviewModal.createPreviewModal(image);
    IUWPreviewModal.openPreviewModal();
  }

  // Shows the "unsupported file type" message for a few seconds.
  function showDropError(root) {
    const message = root.querySelector('.iuw-drop-error');
    if (!message) { return; }
    message.hidden = false;
    clearTimeout(root.dropErrorTimer);
    root.dropErrorTimer = setTimeout(function() { message.hidden = true; }, 3000);
  }

  function acceptsFile(input, file) {
    const rules = (input.getAttribute('accept') || 'image/*')
      .split(',')
      .map(function(rule) { return rule.trim().toLowerCase(); })
      .filter(Boolean);
    const name = file.name.toLowerCase();
    const type = (file.type || '').toLowerCase();
    return rules.some(function(rule) {
      if (rule.startsWith('.')) { return name.endsWith(rule); }
      if (rule.endsWith('/*')) { return type.startsWith(rule.slice(0, -1)); }
      return type === rule;
    });
  }

  function handleRemoveImage(root) {
    const checkbox = root.querySelector('input[type="checkbox"]');
    if (checkbox) {
      checkbox.checked = true;
    }

    const fileInput = root.querySelector('input[type="file"]');
    fileInput.value = '';
    root.classList.add('empty');
  }

  // Restores the preview to the value rendered by the server.
  function resetWidget(root) {
    const initialUrl = root.dataset.raw;
    const previewImage = root.querySelector('.iuw-image-preview img');
    if (previewImage && previewImage.src.startsWith('blob:')) {
      URL.revokeObjectURL(previewImage.src);
    }
    if (!initialUrl) {
      if (previewImage) { previewImage.remove(); }
      root.classList.add('empty');
      return;
    }
    previewImage.src = initialUrl;
    const checkbox = root.querySelector('input[type="checkbox"]');
    root.classList.toggle('empty', !!(checkbox && checkbox.checked));
  }

  document.addEventListener('reset', function(evt) {
    const roots = evt.target.querySelectorAll('.iuw-root');
    if (!roots.length) { return; }
    // The reset event fires before the browser resets the inputs.
    setTimeout(function() { roots.forEach(resetWidget); });
  });

  document.addEventListener('click', function(evt) {
    const { target } = evt;
    const emptyMarker = target.closest('.iuw-empty');
    if (emptyMarker) {
      return handleEmptyMarkerClick(emptyMarker);
    }

    const deleteButton = target.closest('.iuw-delete-icon');
    if (deleteButton) {
      return handleRemoveImage(target.closest('.iuw-root'));
    }

    const previewButton = target.closest('.iuw-preview-icon');
    if (previewButton) {
      return handlePreviewImage(target.closest('.iuw-image-preview'));
    }

    const previewItem = target.closest('.iuw-image-preview');
    if (previewItem) {
      const root = target.closest('.iuw-root');
      const action = root.dataset.imageClick;
      if (action === 'preview') {
        return handlePreviewImage(previewItem);
      }
      if (action === 'none') {
        return;
      }
      root.querySelector('input[type="file"]').click();
    }
  });

  document.addEventListener('dragenter', function(evt) {
    const root = evt.target.closest('.iuw-root');
    if (!root) { return; }

    draggingWidget = root;
    root.classList.add('drop-zone');
  });

  document.addEventListener('dragover', function(evt) {
    const root = evt.target.closest('.iuw-root');
    if (!root) { return; }

    evt.preventDefault();
  });

  document.addEventListener('dragleave', function(evt) {
    if (evt.relatedTarget && evt.relatedTarget.closest('.iuw-root') === draggingWidget) {
      return;
    }
    const root = evt.target.closest('.iuw-root');
    if (!root) { return; }

    root.classList.remove('drop-zone');
    draggingWidget = null;
  });

  document.addEventListener('dragend', function(evt) {
    const root = evt.target.closest('.iuw-root');
    if (!root) { return; }

    root.classList.remove('drop-zone');
  });

  document.addEventListener('drop', function(evt) {
    const root = draggingWidget;
    if (!root) { return; }

    evt.preventDefault();

    draggingWidget = null;
    root.classList.remove('drop-zone');

    // The input holds a single file: keep the first one it accepts, so the
    // preview and the submitted file are the same.
    const fileInput = root.querySelector('input[type="file"]');
    const file = Array.from(evt.dataTransfer.files).find(function(item) {
      return acceptsFile(fileInput, item);
    });
    if (!file) {
      if (evt.dataTransfer.files.length) { showDropError(root); }
      return;
    }

    const dataTransfer = new DataTransfer();
    dataTransfer.items.add(file);
    fileInput.files = dataTransfer.files;
    changeImagePreview(root, fileInput);
  });
})();
