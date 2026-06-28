const PREVENT_DEFAULT_KEYS = new Set([
  'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space',
]);

const Input = (() => {
  const held    = {};
  const pressed = {};

  window.addEventListener('keydown', e => {
    if (PREVENT_DEFAULT_KEYS.has(e.code)) e.preventDefault();
    if (!held[e.code]) pressed[e.code] = true;
    held[e.code] = true;
  });

  window.addEventListener('keyup', e => {
    delete held[e.code];
  });

  return {
    isDown(code)    { return !!held[code]; },
    wasPressed(code) {
      const v = !!pressed[code];
      delete pressed[code];
      return v;
    },
    endFrame() {
      for (const k in pressed) delete pressed[k];
    },
  };
})();
