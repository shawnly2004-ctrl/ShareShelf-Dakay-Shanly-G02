(() => {
  const requestList = document.querySelector('[data-request-updates]');
  if (!requestList) return;

  const updateUrl = requestList.dataset.requestUpdateUrl;
  const initialVersion = requestList.dataset.requestVersion;
  let checking = false;

  const checkForUpdates = async () => {
    if (checking || document.visibilityState !== 'visible') return;
    checking = true;

    try {
      const response = await fetch(updateUrl, {
        cache: 'no-store',
        credentials: 'same-origin',
        headers: { Accept: 'application/json' },
      });
      if (!response.ok) {
        throw new Error(`Request update check failed with status ${response.status}.`);
      }

      const { version } = await response.json();
      if (version !== initialVersion) window.location.reload();
    } catch (error) {
      console.error('Unable to check for request updates.', error);
    } finally {
      checking = false;
    }
  };

  checkForUpdates();
  window.setInterval(checkForUpdates, 8000);
  document.addEventListener('visibilitychange', checkForUpdates);
})();
