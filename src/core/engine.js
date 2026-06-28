const CANVAS_W = 1920;
const CANVAS_H = 1080;

const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
canvas.width = CANVAS_W;
canvas.height = CANVAS_H;
ctx.imageSmoothingEnabled = false;

function resizeCanvas() {
  const scale = Math.min(window.innerWidth / CANVAS_W, window.innerHeight / CANVAS_H);
  canvas.style.width  = `${CANVAS_W * scale}px`;
  canvas.style.height = `${CANVAS_H * scale}px`;
}
window.addEventListener('resize', resizeCanvas);
resizeCanvas();

class AnimSprite {
  constructor(frames, frameDurationMs, loop) {
    this.frames = frames;
    this.frameDurationMs = frameDurationMs;
    this.loop = loop;
    this.frame = 0;
    this.elapsed = 0;
    this.done = false;
  }

  update(dt) {
    if (this.done) return;
    this.elapsed += dt;
    while (this.elapsed >= this.frameDurationMs) {
      this.elapsed -= this.frameDurationMs;
      this.frame++;
      if (this.frame >= this.frames.length) {
        if (this.loop) {
          this.frame = 0;
        } else {
          this.frame = this.frames.length - 1;
          this.done = true;
        }
      }
    }
  }

  // dw/dh: 顯示尺寸（px），省略則按原始尺寸繪製
  draw(x, y, dw, dh) {
    if (dw !== undefined && dh !== undefined) {
      ctx.drawImage(this.frames[this.frame], Math.round(x), Math.round(y), dw, dh);
    } else {
      ctx.drawImage(this.frames[this.frame], Math.round(x), Math.round(y));
    }
  }

  reset() {
    this.frame = 0;
    this.elapsed = 0;
    this.done = false;
  }
}

// pad: 補零位數，0 = 不補零（預設 2）
function loadFrames(dir, prefix, count, pad = 2) {
  const imgs = Array.from({ length: count }, (_, i) => {
    const img = new Image();
    const num = pad > 0 ? String(i + 1).padStart(pad, '0') : String(i + 1);
    img.src = `${dir}/${prefix}-${num}.png`;
    return img;
  });
  return Promise.all(
    imgs.map(img => new Promise((res, rej) => {
      img.onload = res;
      img.onerror = () => rej(new Error(`Cannot load ${img.src}`));
    }))
  ).then(() => imgs);
}

let lastTime = 0;

function startGameLoop(update, draw) {
  function tick(ts) {
    const dt = lastTime ? Math.min(ts - lastTime, 100) : 16;
    lastTime = ts;
    update(dt);
    ctx.clearRect(0, 0, CANVAS_W, CANVAS_H);
    draw();
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}
