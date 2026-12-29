const IUWPreviewModal = {
    isOpen: false,
    previousOverflow: '',
    opener: null,
    openPreviewModal: function() {
        const modal = document.getElementById('iuw-modal-element');
        if (!modal) {
            return;
        }
        if (!IUWPreviewModal.isOpen) {
            IUWPreviewModal.isOpen = true;
            IUWPreviewModal.previousOverflow = document.body.style.overflow;
            IUWPreviewModal.opener = document.activeElement;
            document.addEventListener('keydown', IUWPreviewModal.onKeyDown);
        }
        document.body.style.overflow = 'hidden';
        setTimeout(function() {
            modal.classList.add('visible');
            modal.classList.remove('hide');
            modal.querySelector('.iuw-modal-close').focus();
        }, 50);
    },
    closePreviewModal: function() {
        const modal = document.getElementById('iuw-modal-element');
        if (modal) {
            modal.classList.remove('visible');
            modal.classList.add('hide');
            setTimeout(function() {
                modal.remove();
            }, 300);
        }
        if (!IUWPreviewModal.isOpen) {
            return;
        }
        IUWPreviewModal.isOpen = false;
        document.body.style.overflow = IUWPreviewModal.previousOverflow;
        document.removeEventListener('keydown', IUWPreviewModal.onKeyDown);
        const opener = IUWPreviewModal.opener;
        IUWPreviewModal.opener = null;
        if (opener && opener.isConnected && opener.focus) {
            opener.focus();
        }
    },
    onKeyDown: function(e) {
        if (e.key === 'Escape') {
            IUWPreviewModal.closePreviewModal();
            return;
        }
        // The close button is the only focusable element: keep focus on it.
        if (e.key === 'Tab') {
            const closeButton = document.querySelector('#iuw-modal-element .iuw-modal-close');
            if (closeButton) {
                e.preventDefault();
                closeButton.focus();
            }
        }
    },
    onModalClick: function (e) {
        if (e && e.target) {
            const element = e.target;
            if (element.closest('img.iuw-modal-image-preview-item')) {
                return;
            }
        }
        IUWPreviewModal.closePreviewModal();
    },
    showPreview: function (previewItem) {
        const image = previewItem.querySelector('img');
        if (!image) {
            return;
        }
        const button = previewItem.querySelector('.iuw-preview-icon');
        IUWPreviewModal.createPreviewModal(image.cloneNode(true), button ? button.dataset : {});
        IUWPreviewModal.openPreviewModal();
    },
    createPreviewModal: function (image, labels = {}) {
        // Opening twice quickly must not leave two modals with the same id.
        const existing = document.getElementById('iuw-modal-element');
        if (existing) {
            existing.remove();
        }

        image.className = '';
        image.classList.add('iuw-modal-image-preview-item');

        const modal = document.createElement('div');
        modal.id = 'iuw-modal-element';
        modal.classList.add('iuw-modal', 'hide');
        modal.setAttribute('role', 'dialog');
        modal.setAttribute('aria-modal', 'true');
        modal.setAttribute('aria-label', labels.modalLabel || 'Image preview');
        modal.addEventListener('click', IUWPreviewModal.onModalClick);

        const preview = document.createElement('div');
        preview.classList.add('iuw-modal-image-preview');
        preview.innerHTML = '<button type="button" class="iuw-modal-close"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" xmlns:xlink="http://www.w3.org/1999/xlink" xml:space="preserve" width="100%" height="100%" aria-hidden="true"><path xmlns="http://www.w3.org/2000/svg" d="m289.94 256 95-95A24 24 0 0 0 351 127l-95 95-95-95a24 24 0 0 0-34 34l95 95-95 95a24 24 0 1 0 34 34l95-95 95 95a24 24 0 0 0 34-34z"></path></svg></button>';
        preview.querySelector('.iuw-modal-close').setAttribute('aria-label', labels.closeLabel || 'Close');
        preview.appendChild(image);
        modal.appendChild(preview);

        document.body.appendChild(modal);
        return modal;
    }
};
