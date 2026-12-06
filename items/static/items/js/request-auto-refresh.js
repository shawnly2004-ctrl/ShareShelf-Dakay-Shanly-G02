(() => {
  const notificationBadge = document.querySelector('[data-unread-notification-count]');
  if (!notificationBadge) return;

  const requestList = document.querySelector('[data-request-updates]');
  const updateUrl = notificationBadge.dataset.updateUrl;
  const initialVersion = requestList ? requestList.dataset.requestVersion : null;
  let checking = false;

  const updateNotificationBadge = (unreadCount) => {
    if (!Number.isInteger(unreadCount) || unreadCount < 0) return;

    notificationBadge.hidden = unreadCount === 0;
    notificationBadge.textContent = unreadCount > 99 ? '99+' : String(unreadCount);

    const notificationLink = notificationBadge.closest('a');
    if (notificationLink) {
      if (unreadCount > 0) {
        notificationLink.setAttribute('aria-label', `Notifications, ${unreadCount} unread`);
      } else {
        notificationLink.removeAttribute('aria-label');
      }
    }
  };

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

      const { version, unread_count: unreadCount } = await response.json();
      updateNotificationBadge(unreadCount);
      if (requestList && version !== initialVersion) window.location.reload();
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
