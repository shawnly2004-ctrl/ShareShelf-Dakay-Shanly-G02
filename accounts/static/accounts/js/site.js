(() => {
  if (!window.bootstrap || !window.bootstrap.Alert) return;

  document.querySelectorAll('.site-message').forEach((message) => {
    const delay = message.classList.contains('alert-danger') ? 8000 : 5000;
    const alert = window.bootstrap.Alert.getOrCreateInstance(message);

    window.setTimeout(() => {
      if (message.isConnected) alert.close();
    }, delay);
  });
})();
