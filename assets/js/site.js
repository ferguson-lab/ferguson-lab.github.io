/* Ferguson Lab site — small progressive enhancements. No dependencies. */
(function () {
  'use strict';

  /* Dark theme by default; the header toggle switches to light and
     remembers the choice for the visitor. */
  var root = document.documentElement;
  var theme = 'dark';
  try {
    if (localStorage.getItem('theme') === 'light') {
      theme = 'light';
    }
  } catch (error) {
    /* Private browsing or storage disabled: stay dark. */
  }
  root.setAttribute('data-theme', theme);

  var nav = document.querySelector('.primary-nav');
  if (nav) {
    var switchWrap = document.createElement('div');
    switchWrap.className = 'theme-switch';

    var toggle = document.createElement('button');
    toggle.type = 'button';
    toggle.className = 'theme-toggle';

    function updateToggle() {
      var next = theme === 'dark' ? 'light' : 'dark';
      toggle.textContent = theme === 'dark' ? 'Light mode' : 'Dark mode';
      toggle.setAttribute('aria-label', 'Switch to ' + next + ' mode');
    }

    toggle.addEventListener('click', function () {
      theme = theme === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', theme);
      try {
        localStorage.setItem('theme', theme);
      } catch (error) {
        /* The theme still changes for this page. */
      }
      updateToggle();
    });

    updateToggle();
    switchWrap.appendChild(toggle);
    nav.parentNode.insertBefore(switchWrap, nav.nextSibling);
  }

  /* Simulation gallery topic filter. All cards are visible without JS. */
  var filterButtons = document.querySelectorAll('.filter-btn');
  var cards = document.querySelectorAll('.sim-card');
  var status = document.getElementById('filter-status');

  if (filterButtons.length && cards.length) {
    filterButtons.forEach(function (button) {
      button.addEventListener('click', function () {
        var filter = button.getAttribute('data-filter') || 'all';
        var shown = 0;

        filterButtons.forEach(function (other) {
          other.setAttribute('aria-pressed', other === button ? 'true' : 'false');
        });

        cards.forEach(function (card) {
          var topics = (card.getAttribute('data-topics') || '').split(/\s+/);
          var level = card.getAttribute('data-level') || '';
          var matches = filter === 'all' || topics.indexOf(filter) !== -1 || level === filter;
          if (matches) {
            card.hidden = false;
            shown += 1;
          } else {
            card.hidden = true;
          }
        });

        if (status) {
          status.textContent = shown + (shown === 1 ? ' simulation shown' : ' simulations shown') +
            (filter === 'all' ? '.' : ' in this topic.');
        }
      });
    });
  }

  /* "Open full screen" links open the stand-alone demo in a new tab; add
     rel=noopener only in markup (kept static for no-JS users). */
})();