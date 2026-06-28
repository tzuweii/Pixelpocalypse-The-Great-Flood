const pixelDraw = {
  rect(x, y, w, h, color) {
    ctx.fillStyle = color;
    ctx.fillRect(Math.round(x), Math.round(y), w, h);
  },
  sprite(img, x, y) {
    ctx.drawImage(img, Math.round(x), Math.round(y));
  },
};
