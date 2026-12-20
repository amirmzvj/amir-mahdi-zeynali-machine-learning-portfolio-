// Live mortgage preview via the JSON API (the form also works without JS).
(function () {
  var form = document.getElementById("mortgage-form");
  var live = document.getElementById("live-result");
  if (!form || !live) return;
  var fa = function (n) { return Number(n).toLocaleString("fa-IR") + " تومان"; };
  function update() {
    var params = new URLSearchParams(new FormData(form));
    fetch("/real-estate/api/mortgage/?" + params.toString())
      .then(function (r) { return r.json(); })
      .then(function (data) {
        if (data.error) { live.hidden = true; return; }
        live.hidden = false;
        live.querySelector('[data-field="principal"]').textContent = fa(data.principal);
        live.querySelector('[data-field="monthly_payment"]').textContent = fa(data.monthly_payment);
        live.querySelector('[data-field="total_interest"]').textContent = fa(data.total_interest);
      })
      .catch(function () { live.hidden = true; });
  }
  form.addEventListener("input", update);
  update();
})();
