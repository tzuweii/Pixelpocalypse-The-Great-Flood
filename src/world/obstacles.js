const Obstacles = (() => {
  const SPAWN_INTERVAL = 4000;

  // 所有障礙物固定從水面向上生長，高度設計為需要跳躍才能越過
  const OBS_HEIGHT_MIN = 156;
  const OBS_HEIGHT_MAX = 204;
  const OBS_WIDTH_MIN  = 96;
  const OBS_WIDTH_MAX  = 156;

  let list  = [];
  let timer = 0;

  function spawn(worldOffset, waterY) {
    const h = (OBS_HEIGHT_MIN + Math.random() * (OBS_HEIGHT_MAX - OBS_HEIGHT_MIN)) | 0;
    const w = (OBS_WIDTH_MIN  + Math.random() * (OBS_WIDTH_MAX  - OBS_WIDTH_MIN))  | 0;
    list.push({ worldX: worldOffset + CANVAS_W + 80, y: waterY - h, w, h });
  }

  return {
    reset() { list = []; timer = 0; },

    update(dt, worldOffset, waterY) {
      timer += dt;
      if (timer >= SPAWN_INTERVAL) {
        timer -= SPAWN_INTERVAL;
        spawn(worldOffset, waterY);
      }
      list = list.filter(o => (o.worldX - worldOffset) > -100);
    },

    draw(worldOffset) {
      for (const o of list) {
        const sx = o.worldX - worldOffset;
        pixelDraw.rect(sx, o.y, o.w, o.h, '#5a3820');
      }
    },

    collide(worldOffset, sx, sy, sw, sh) {
      for (const o of list) {
        if (Physics.rectsOverlap(sx, sy, sw, sh, o.worldX - worldOffset, o.y, o.w, o.h))
          return true;
      }
      return false;
    },
  };
})();
