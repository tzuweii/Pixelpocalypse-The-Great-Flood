const BOAT_X = 260;

// V01 顯示尺寸（小型載具 = 512 × 0.5，整數比）
const V01_DISP  = 256;
const V01_SCALE = V01_DISP / 512;  // 0.5

// hull 底部在顯示空間的 y（pipeline-meta opaque_bbox_after_alignment[3] = 387）
const V01_HULL_BOTTOM_DISP = Math.round(387 * V01_SCALE);  // 194
const GROUND_Y = WATER_Y - V01_HULL_BOTTOM_DISP;

// 碰撞框（縮放後的 opaque bbox，略內縮）
const BOAT_COLL = {
  x: Math.round(40  * V01_SCALE),
  y: Math.round(160 * V01_SCALE),
  w: Math.round(340 * V01_SCALE),
  h: Math.round(220 * V01_SCALE),
};

// 跳躍物理（3x 縮放）
const GRAVITY    = 2700;
const JUMP_FORCE = 1140;

// 捲動速度（px/s，3x 縮放）
const SCROLL_SPEED = { idle: 270, paddle: 390, boost: 480, jump: 480, impact: 135, recover: 255 };
const PIXELS_PER_METER = 180;

const IDLE_DIR    = 'assets/sprites/vehicles/v01_shelter_boat/idle/frames';
const IDLE_PREFIX = 'idle';
const IDLE_COUNT  = 8;

const V01 = {
  dispW: 444,
  dispH: 444,
  // 目前只有 idle 素材，其他狀態暫以 idle 幀代替
  states: {
    idle:    { dir: IDLE_DIR, prefix: IDLE_PREFIX, frames: IDLE_COUNT, pad: 2, loop: true  },
    paddle:  { dir: IDLE_DIR, prefix: IDLE_PREFIX, frames: IDLE_COUNT, pad: 2, loop: true  },
    boost:   { dir: IDLE_DIR, prefix: IDLE_PREFIX, frames: IDLE_COUNT, pad: 2, loop: true  },
    jump:    { dir: IDLE_DIR, prefix: IDLE_PREFIX, frames: IDLE_COUNT, pad: 2, loop: true  },
    impact:  { dir: IDLE_DIR, prefix: IDLE_PREFIX, frames: IDLE_COUNT, pad: 2, loop: false },
    recover: { dir: IDLE_DIR, prefix: IDLE_PREFIX, frames: IDLE_COUNT, pad: 2, loop: false },
  },
};

const sprites  = {};
let state      = 'idle';
let worldOffset = 0;
let distance   = 0;
let boatY      = GROUND_Y;
let velocityY  = 0;
let isGrounded = true;

function setState(name) {
  if (state === name) return;
  state = name;
  sprites[name].reset();
}

function land() {
  boatY      = GROUND_Y;
  velocityY  = 0;
  isGrounded = true;
  const moving = Input.isDown('ArrowLeft')  || Input.isDown('ArrowRight') ||
                 Input.isDown('KeyA')        || Input.isDown('KeyD');
  setState(moving ? 'paddle' : 'idle');
}

async function init() {
  const results = await Promise.all(
    Object.entries(V01.states).map(([name, def]) =>
      loadFrames(def.dir, def.prefix, def.frames, def.pad)
        .then(frames => [name, new AnimSprite(frames, 100, def.loop)])
    )
  );
  results.forEach(([name, sprite]) => { sprites[name] = sprite; });
  startGameLoop(update, draw);
}

function update(dt) {
  const dtSec = dt / 1000;

  // 世界捲動（空中維持 jump 速度）
  const scrollState = isGrounded ? state : 'jump';
  worldOffset += (SCROLL_SPEED[scrollState] ?? 90) * dtSec;
  distance = Math.floor(worldOffset / PIXELS_PER_METER);

  // 垂直物理
  if (!isGrounded) {
    velocityY += GRAVITY * dtSec;
    boatY     += velocityY * dtSec;
    if (boatY >= GROUND_Y) land();
  }

  // 動畫更新（空中時 boost 動畫播完後停在最後一幀）
  sprites[state].update(dt);

  // 障礙物
  Obstacles.update(dt, worldOffset, WATER_Y);

  // 碰撞偵測（impact / recover 期間無敵；jump 期間由 boatY 物理決定是否碰）
  if (state !== 'impact' && state !== 'recover') {
    const cx = BOAT_X + BOAT_COLL.x;
    const cy = boatY  + BOAT_COLL.y;
    if (Obstacles.collide(worldOffset, cx, cy, BOAT_COLL.w, BOAT_COLL.h)) {
      setState('impact');
      // 空中撞到 → 強制落地
      if (!isGrounded) { boatY = GROUND_Y; velocityY = 0; isGrounded = true; }
    }
  }

  // 狀態轉換
  if      (state === 'impact'  && sprites.impact.done)  setState('recover');
  else if (state === 'recover' && sprites.recover.done) setState('idle');
  else if (isGrounded && (state === 'idle' || state === 'paddle')) {
    if (Input.wasPressed('Space')) {
      setState('jump');
      velocityY  = -JUMP_FORCE;
      isGrounded = false;
    } else {
      const moving = Input.isDown('ArrowLeft')  || Input.isDown('ArrowRight') ||
                     Input.isDown('KeyA')        || Input.isDown('KeyD');
      setState(moving ? 'paddle' : 'idle');
    }
  }

  Input.endFrame();
}

function draw() {
  pixelDraw.rect(0, 0, CANVAS_W, CANVAS_H, P.SKY);
  pixelDraw.rect(0, WATER_Y, CANVAS_W, CANVAS_H - WATER_Y, P.WATER);
  pixelDraw.rect(0, WATER_Y, CANVAS_W, 2, P.WATER_SURFACE);

  Obstacles.draw(worldOffset);

  // 空中時在水面畫落點影子
  if (!isGrounded) {
    const lift = GROUND_Y - boatY;           // 離水面高度（px）
    const alpha = Math.max(0.05, 0.35 - lift / 200);
    ctx.save();
    ctx.globalAlpha = alpha;
    ctx.fillStyle = '#000000';
    ctx.fillRect(BOAT_X + 20, WATER_Y - 4, V01_DISP - 40, 4);
    ctx.restore();
  }

  sprites[state].draw(BOAT_X, boatY, V01_DISP, V01_DISP);
  HUD.draw(distance);

  ctx.fillStyle = 'rgba(255,255,255,0.4)';
  ctx.font = '28px monospace';
  ctx.fillText(`${state}${isGrounded ? '' : ' ↑'}`, 16, 40);
}

init().catch(err => {
  console.error(err);
  ctx.fillStyle = '#ff4444';
  ctx.font = '14px monospace';
  ctx.fillText('載入失敗，請開啟 DevTools 查看錯誤', 20, CANVAS_H / 2);
});
