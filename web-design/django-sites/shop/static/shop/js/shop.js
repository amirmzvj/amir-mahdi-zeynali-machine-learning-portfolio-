// Progressive enhancement: auto-submit the toolbar when sort/category changes.
document.querySelectorAll("[data-autosubmit]").forEach(function (el) {
  el.addEventListener("change", function () { el.form.submit(); });
});
document.querySelectorAll('.toolbar select[name="category"]').forEach(function (el) {
  el.addEventListener("change", function () { el.form.submit(); });
});
