// Wrapped in an IIFE so helpers with generic names (initialize, getPrefix,
// ...) do not leak to the global scope and clash with other admin scripts.
(function() {
  function updateEmptyState(root) {
    const items = root.querySelectorAll('.inline-related:not(.empty-form):not(.deleted)');
    root.classList.toggle('empty', items.length == 0);
  }

  function updateElementIndex(element, prefix, index) {
    const findRegex = new RegExp('(' + prefix + '-(\\d+|__prefix__))');
    const replacement = prefix + '-' + index;
    // replace at [for]
    const forAttr = element.getAttribute('for');
    if (forAttr) {
      element.setAttribute('for', forAttr.replace(findRegex, replacement));
    }
    // replace at [id]
    const idAttr = element.getAttribute('id');
    if (idAttr) {
      element.setAttribute('id', idAttr.replace(findRegex, replacement));
    }
    // replace at [name]
    const nameAttr = element.getAttribute('name');
    if (nameAttr) {
      element.setAttribute('name', nameAttr.replace(findRegex, replacement));
    }
  }

  function updateAllElementsIndexes(element, prefix, index) {
    updateElementIndex(element, prefix, index);
    const elements = element.querySelectorAll('*');
    for (const child of elements) {
      updateElementIndex(child, prefix, index);
    }
  }

  function getPrefix(root) {
    const inlineGroup = root.closest('.inline-group');
    return inlineGroup.getAttribute('data-prefix');
  }

  // Rows the user cannot change have no order input: they cannot be reordered.
  function canReorder(root) {
    const orderField = root.closest('.inline-group').getAttribute('data-order-field');
    if (!orderField) {
      return false;
    }
    return Array
      .from(root.querySelectorAll('.inline-related:not(.empty-form)'))
      .every(function(item) {
        return item.querySelector('input[name$="' + orderField + '"]');
      });
  }

  function updateOrderFields(root) {
    if (!canReorder(root)) {
      return;
    }
    const inlineGroup = root.closest('.inline-group');
    const orderField = inlineGroup.getAttribute('data-order-field');
    const template = root.querySelector('.inline-related.empty-form');

    const orderSelector = 'input[name$="' + orderField + '"]';
    Array
      .from(root.querySelectorAll('.inline-related:not(.empty-form):not(.deleted)'))
      .map(function(item){
        const orderField = item.querySelector(orderSelector);
        return {
          item: item,
          order: parseInt(orderField.value),
        };
      })
      .sort(function(a, b) {
        return a.order - b.order;
      })
      .map(function(item, index) {
        return {
          item: item.item,
          order: index + 1,
        }
      })
      .forEach(function(item){
        const orderField = item.item.querySelector(orderSelector);
        orderField.value = item.order;

        item.item.parentElement.insertBefore(item.item, template);
      });
  }

  function updateAllIndexes(root) {
    const prefix = getPrefix(root);
    const elements = root.querySelectorAll('.inline-related:not(.empty-form)');
    const activeCount = root.querySelectorAll('.inline-related:not(.empty-form):not(.deleted)').length;

    let index = 0;
    for (const item of elements) {
      updateAllElementsIndexes(item, prefix, index);
      index += 1;
    }

    const totalForms = document.querySelector('#id_' + prefix + '-TOTAL_FORMS');
    const maxNumForms = document.querySelector('#id_' + prefix + '-MAX_NUM_FORMS');
    const maxCount = maxNumForms.value === '' ? Number.MAX_SAFE_INTEGER : parseInt(maxNumForms.value, 10)

    totalForms.value = index.toString();
    // Not rendered when the user has no add permission.
    const addButton = root.querySelector('.iuw-add-image-btn');
    if (addButton) {
      addButton.classList.toggle('visible-by-number', maxCount - activeCount > 0);
    }

    updateEmptyState(root);
    updateOrderFields(root);
  }

  function getNext(root, prefix) {
    let next = 1;
    while (!!root.querySelector('#' + prefix + '-' + next)) {
      next = next + 1;
    }
    return next;
  }

  // Previews use object URLs: release the previous one so replaced or removed
  // images do not keep their file in memory.
  function setPreviewFile(img, file) {
    releasePreview(img);
    img.src = URL.createObjectURL(file);
  }

  function releasePreview(img) {
    if (img && img.src.startsWith('blob:')) {
      URL.revokeObjectURL(img.src);
    }
  }

  function cloneFromEmptyTemplate(root) {
    const template = root.querySelector('.inline-related.empty-form');
    if (!template) {
        return null;
    }

    const prefix = getPrefix(root);
    const row = template.cloneNode(true);
    row.classList.remove('empty-form', 'last-related');
    row.setAttribute('data-candelete', 'true');
    row.id = prefix + '-' + getNext(root, prefix);

    template.parentElement.insertBefore(row, template);

    const inlineGroup = root.closest('.inline-group');
    const orderField = inlineGroup.getAttribute('data-order-field');
    if (!orderField) {
      return row;
    }
    const orderSelector = 'input[name$="' + orderField + '"]';
    const inputs = inlineGroup.querySelectorAll(orderSelector)
    // Read-only rows have no order input: start after them.
    let order = root.querySelectorAll('.inline-related:not(.empty-form)').length;
    for (const input of inputs) {
      if (parseInt(input.value, 10) >= order) {
        order = parseInt(input.value, 10) + 1;
      }
    }
    row.querySelector(orderSelector).value = order;

    return row;
  }

  // Shows the "unsupported file type" message for a few seconds.
  function showDropError(root) {
    const message = root.querySelector('.iuw-drop-error');
    if (!message) { return; }
    message.hidden = false;
    clearTimeout(root.dropErrorTimer);
    root.dropErrorTimer = setTimeout(function() { message.hidden = true; }, 3000);
  }

  function handleAddNewImage(root, tempFileInput, inputFiles = null) {
    const files = inputFiles || tempFileInput.files || [];
    if (!files.length) {
      return;
    }
    const acceptInput = root.querySelector('.temp_file');
    const images = Array.from(files).filter(function(file) {
      return IUWFiles.accepts(acceptInput, file);
    });
    if (!images.length) {
      showDropError(root);
    }
    for (const file of images) {
      if (!root.querySelector('.iuw-add-image-btn').classList.contains('visible-by-number')) {
        break;
      };
      const row = cloneFromEmptyTemplate(root);
      const img = document.createElement('img');
      setPreviewFile(img, file);
      row.appendChild(img);
      const rowFileInput = row.querySelector('input[type=file]');

      const dataTransferList = new DataTransfer();
      dataTransferList.items.add(file);
      rowFileInput.files = dataTransferList.files;

      updateAllIndexes(root);
    }

    if (!tempFileInput) {
      return;
    }
    tempFileInput.value = null
  }

  document.addEventListener('change', function(evt) {
    const root = evt.target.closest('.iuw-inline-root');
    if (!root) { return; }

    const inlineRelated = evt.target.closest('.inline-related:not(.empty-form),.temp_file');
    if (!inlineRelated) { return; }

    const fileInput = evt.target.closest('input[type="file"]')
    if (!fileInput?.files.length) { return; }

    if (fileInput.classList.contains('temp_file')) {
      return handleAddNewImage(root, fileInput);
    }

    const [file] = fileInput.files;
    let imgTag = inlineRelated.querySelector('img');
    if (!imgTag) {
      // Rows rendered again with errors have no preview.
      imgTag = document.createElement('img');
      inlineRelated.appendChild(imgTag);
    }
    const errors = inlineRelated.querySelector('.iuw-errors');
    if (errors) { errors.remove(); }
    setPreviewFile(imgTag, file);
  });

  function handlePreviewImage(previewItem) {
    let image = previewItem.querySelector('img');
    if (!image) {
        return;
    }
    image = image.cloneNode(true);
    IUWPreviewModal.createPreviewModal(image);
    IUWPreviewModal.openPreviewModal();
  }

  function handleRemoveImage(previewItem) {
    const root = previewItem.closest('.iuw-inline-root');

    if (previewItem.classList.contains('has_original')) {
      // Optional images also have a clear checkbox: select DELETE by name. It
      // is not rendered when the image cannot be deleted.
      const deleteInput = previewItem.querySelector('input[type=checkbox][name$="-DELETE"]');
      if (!deleteInput) { return; }
      previewItem.classList.add('deleted');
      deleteInput.checked = true;
    } else {
      releasePreview(previewItem.querySelector('img'));
      previewItem.parentElement.removeChild(previewItem);
    }

    updateAllIndexes(root);
  }

  document.addEventListener('click', function(evt) {
    const target = evt.target;
    const root = target.closest('.iuw-inline-root');
    if (!root) {
      return;
    }

    const emptyMarker = target.closest('.iuw-empty');
    if (emptyMarker) {
      return root.querySelector('.temp_file').click();
    }

    const deleteButton = target.closest('.iuw-delete-icon');
    if (deleteButton) {
      return handleRemoveImage(target.closest('.inline-related'));
    }

    if (target.closest('.iuw-add-image-btn')) {
      root.querySelector('.temp_file').click();
      return;
    }

    if (target.closest('.iuw-preview-icon')) {
      return handlePreviewImage(target.closest('.inline-related'));
    }

    const inlineRelated = target.closest('.inline-related');
    if (inlineRelated) {
      const action = root.dataset.imageClick;
      const fileInput = inlineRelated.querySelector('input[type="file"]');
      if (action === 'none') {
        return;
      }
      // Read-only images have no file input to open.
      if (action === 'preview' || !fileInput) {
        return handlePreviewImage(inlineRelated);
      }
      fileInput.click();
    }
  });

  // Drag state is kept per root and only counts events targeting elements
  // inside it, so drags elsewhere on the page do not affect the widget.
  function getDropRoot(evt) {
    const root = evt.target.closest && evt.target.closest('.iuw-inline-root');
    if (!root || root.classList.contains('dragging')) { return null; }
    if (!root.querySelector('.iuw-add-image-btn')) { return null; }
    return root;
  }

  function resetDropZone(root) {
    root.dragCounter = 0;
    root.classList.remove('drop-zone');
  }

  document.addEventListener('dragenter', function(evt) {
    const root = getDropRoot(evt);
    if (!root) { return; }

    root.dragCounter = (root.dragCounter || 0) + 1;
    root.classList.add('drop-zone');
  });

  document.addEventListener('dragover', function(evt) {
    const root = evt.target.closest('.iuw-inline-root');
    if (!root || !root.querySelector('.iuw-add-image-btn')) { return; }

    evt.preventDefault();
  });

  document.addEventListener('dragleave', function(evt) {
    const root = getDropRoot(evt);
    if (!root) { return; }

    root.dragCounter = Math.max((root.dragCounter || 0) - 1, 0);
    if (root.dragCounter === 0) {
      root.classList.remove('drop-zone');
    }
  });

  document.addEventListener('drop', function(evt) {
    const root = getDropRoot(evt);
    if (!root) { return; }

    evt.preventDefault();
    resetDropZone(root);

    handleAddNewImage(root, null, evt.dataTransfer.files);
  });

  function handleFinishOrdering (previewsContainer) {
    const root = previewsContainer.closest('.iuw-inline-root');
    root.classList.remove('dragging');
    resetDropZone(root);
    const inlineGroup = previewsContainer.closest('.inline-group');
    const orderField = inlineGroup.getAttribute('data-order-field');
    if (!orderField) {
      return;
    }
    const orderSelector = 'input[name$="' + orderField + '"]';

    const inlines = previewsContainer.querySelectorAll('.inline-related:not(.empty-form)');
    let order = 1;
    for (const inline of inlines) {
      const orderInput = inline.querySelector(orderSelector)
      orderInput.value = order;
      order += 1;
    }

    updateAllIndexes(root);
  }

  function handleBeginOrdering(previewsContainer) {
    const root = previewsContainer.closest('.iuw-inline-root');
    root.classList.add('dragging');
  }

  function initialize(doc) {
    if (!doc) {
      doc = document;
    }
    const items = Array.from(doc.querySelectorAll('.iuw-inline-root .previews'));
    for (const item of items) {
      const root = item.closest('.iuw-inline-root');
      updateAllIndexes(root);

      if (!canReorder(root)) {
        continue;
      }

      new Sortable(item, {
        onStart: function(evt) {
          handleBeginOrdering(evt.to);
        },
        onEnd: function(evt) {
          handleFinishOrdering(evt.to);
        }
      });
    }
  }

  document.addEventListener('DOMContentLoaded', function() {
    initialize();
  });
  document.addEventListener('htmx:afterSwap', function(ev) {
    initialize(ev.target);
  });

  // Only initialize is public, for widgets added to the page dynamically.
  window.IUWInline = {
    initialize: initialize,
  };
})();
