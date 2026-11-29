// SchemeKart AI - Background Service Worker for Chrome Extension
// Handles cross-origin requests to local backend avoiding Mixed Content & host CSP restrictions

chrome.runtime.onInstalled.addListener(() => {
  console.log("SchemeKart AI Portal Assistant Extension installed successfully.");
});

chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === "chat") {
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 6000);

    fetch("http://127.0.0.1:8000/api/schemes/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        scheme_id: request.scheme_id || "ind-agri-001",
        message: request.message,
        chat_history: request.chat_history || [],
        language: request.language || "en"
      }),
      signal: controller.signal
    })
      .then(res => {
        clearTimeout(timeoutId);
        if (!res.ok) throw new Error("Backend response error " + res.status);
        return res.json();
      })
      .then(data => {
        sendResponse({ success: true, reply: data.reply });
      })
      .catch(err => {
        clearTimeout(timeoutId);
        console.warn("SchemeKart local backend fetch failed, using fallback:", err);
        sendResponse({ success: false, error: err.message });
      });

    return true; // Keep message channel open for async response
  }
});
