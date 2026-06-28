// Same-origin API call: the SPA fetches /api/hello on its own host. The Layero
// edge serves this bundle (and index.html) from S3 and routes /api/* to the
// FastAPI backend container — no CORS, no build-time API URL.
const el = document.getElementById("api");

fetch("/api/hello")
  .then((r) => r.json())
  .then((j) => {
    el.textContent = "✅ API says: " + j.message + " (served by " + j.served_by + ")";
    el.style.color = "#7ee787";
  })
  .catch((e) => {
    el.textContent = "❌ API error: " + e;
    el.style.color = "#ff7b72";
  });
