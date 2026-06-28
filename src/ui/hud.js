const HUD = {
  draw(distance) {
    ctx.save();
    ctx.fillStyle = 'rgba(255,255,255,0.85)';
    ctx.font = 'bold 36px monospace';
    const text = `${distance} m`;
    ctx.fillText(text, CANVAS_W - ctx.measureText(text).width - 12, 20);
    ctx.restore();
  },
};
