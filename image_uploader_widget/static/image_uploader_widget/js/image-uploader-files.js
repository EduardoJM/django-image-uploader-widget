// Shared by image-uploader-inline.js and image-uploader-widget.js.
window.IUWFiles = {
  // Whether the accept attribute of the input allows the file. Browsers only
  // apply it in the file picker, not to dropped files.
  accepts: function(input, file) {
    const rules = (input.getAttribute('accept') || 'image/*')
      .split(',')
      .map(function(rule) { return rule.trim().toLowerCase(); })
      .filter(Boolean);
    const name = file.name.toLowerCase();
    const type = (file.type || '').toLowerCase();
    return rules.some(function(rule) {
      // The widgets are for images only.
      if (rule === '*/*') { return type.startsWith('image/'); }
      if (rule.startsWith('.')) { return name.endsWith(rule); }
      if (rule.endsWith('/*')) { return type.startsWith(rule.slice(0, -1)); }
      return type === rule;
    });
  },
};
