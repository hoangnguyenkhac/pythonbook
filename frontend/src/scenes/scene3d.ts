import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import type { SceneType, SimStep } from '../types';

export interface SceneRenderer {
  renderStep(sceneType: SceneType, step: SimStep): void;
  resize(): void;
  dispose(): void;
}

function makeTextSprite(
  text: string,
  opts: {
    bg?: string;
    color?: string;
    border?: string;
    fontSize?: number;
    width?: number;
    height?: number;
    scale?: number;
  } = {}
): THREE.Sprite {
  const w = opts.width ?? 256;
  const h = opts.height ?? 96;
  const canvas = document.createElement('canvas');
  canvas.width = w;
  canvas.height = h;
  const ctx = canvas.getContext('2d')!;

  if (opts.bg && opts.bg !== 'transparent') {
    ctx.fillStyle = opts.bg;
    roundRect(ctx, 4, 4, w - 8, h - 8, 16);
    ctx.fill();
  }
  if (opts.border) {
    ctx.strokeStyle = opts.border;
    ctx.lineWidth = 5;
    roundRect(ctx, 4, 4, w - 8, h - 8, 16);
    ctx.stroke();
  }

  ctx.fillStyle = opts.color ?? '#0f172a';
  ctx.font = `700 ${opts.fontSize ?? 32}px "Be Vietnam Pro", sans-serif`;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';

  const lines = String(text).split('\n');
  const lh = (opts.fontSize ?? 32) * 1.18;
  const startY = h / 2 - ((lines.length - 1) * lh) / 2;
  lines.forEach((line, idx) => {
    ctx.fillText(line.slice(0, 22), w / 2, startY + idx * lh, w - 24);
  });

  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  const mat = new THREE.SpriteMaterial({ map: tex, transparent: true });
  const sprite = new THREE.Sprite(mat);
  const scale = opts.scale ?? 1.5;
  sprite.scale.set(scale * (w / h), scale, 1);
  return sprite;
}

function roundRect(ctx: CanvasRenderingContext2D, x: number, y: number, w: number, h: number, r: number): void {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.lineTo(x + w - r, y);
  ctx.quadraticCurveTo(x + w, y, x + w, y + r);
  ctx.lineTo(x + w, y + h - r);
  ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  ctx.lineTo(x + r, y + h);
  ctx.quadraticCurveTo(x, y + h, x, y + h - r);
  ctx.lineTo(x, y + r);
  ctx.quadraticCurveTo(x, y, x + r, y);
  ctx.closePath();
}

export class Scene3DController implements SceneRenderer {
  private container: HTMLElement;
  private renderer: THREE.WebGLRenderer;
  private scene: THREE.Scene;
  private camera: THREE.PerspectiveCamera;
  private controls: OrbitControls;
  private stageGroup: THREE.Group;
  private animId = 0;
  private clock = new THREE.Clock();
  private disposed = false;
  private activeAnimated: Array<(t: number) => void> = [];

  constructor(container: HTMLElement) {
    this.container = container;
    const width = Math.max(container.clientWidth, 320);
    const height = Math.max(container.clientHeight, 260);

    this.scene = new THREE.Scene();
    this.scene.background = new THREE.Color('#f7f2e7');

    this.camera = new THREE.PerspectiveCamera(42, width / height, 0.1, 100);
    this.camera.position.set(0, 5.2, 8.8);

    this.renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'default' });
    this.renderer.setSize(width, height);
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    container.innerHTML = '';
    container.appendChild(this.renderer.domElement);

    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enableDamping = true;
    this.controls.dampingFactor = 0.08;
    this.controls.minDistance = 4.5;
    this.controls.maxDistance = 16;
    this.controls.maxPolarAngle = Math.PI / 2.08;
    this.controls.target.set(0, 0.8, 0);

    // Warm study lamp lighting
    const ambient = new THREE.AmbientLight(0xfff7e6, 0.9);
    this.scene.add(ambient);

    const keyLight = new THREE.DirectionalLight(0xfff1d6, 1.35);
    keyLight.position.set(5, 9, 6);
    keyLight.castShadow = true;
    keyLight.shadow.mapSize.set(1024, 1024);
    keyLight.shadow.camera.near = 1;
    keyLight.shadow.camera.far = 25;
    keyLight.shadow.camera.left = -8;
    keyLight.shadow.camera.right = 8;
    keyLight.shadow.camera.top = 8;
    keyLight.shadow.camera.bottom = -8;
    this.scene.add(keyLight);

    const fillLight = new THREE.DirectionalLight(0xc7d2fe, 0.55);
    fillLight.position.set(-6, 4, -4);
    this.scene.add(fillLight);

    // Subtle paper/wooden tabletop pedestal inside the right page
    const baseGeo = new THREE.BoxGeometry(10.5, 0.25, 6.2);
    const baseMat = new THREE.MeshStandardMaterial({ color: 0xe9dcc7, roughness: 0.85, metalness: 0.04 });
    const baseMesh = new THREE.Mesh(baseGeo, baseMat);
    baseMesh.position.set(0, -0.14, 0);
    baseMesh.receiveShadow = true;
    this.scene.add(baseMesh);

    const gridHelper = new THREE.GridHelper(10, 20, 0xcbd5e1, 0xe2d6c3);
    gridHelper.position.y = 0.005;
    this.scene.add(gridHelper);

    this.stageGroup = new THREE.Group();
    this.scene.add(this.stageGroup);

    this.animate();
  }

  private animate = (): void => {
    if (this.disposed) return;
    this.animId = requestAnimationFrame(this.animate);
    const t = this.clock.getElapsedTime();
    for (const fn of this.activeAnimated) fn(t);
    this.controls.update();
    this.renderer.render(this.scene, this.camera);
  };

  private clearStage(): void {
    this.activeAnimated = [];
    this.stageGroup.traverse((obj) => {
      if ((obj as THREE.Mesh).geometry) {
        (obj as THREE.Mesh).geometry.dispose();
      }
      const mat = (obj as THREE.Mesh).material;
      if (Array.isArray(mat)) {
        mat.forEach((m) => this.disposeMaterial(m));
      } else if (mat) {
        this.disposeMaterial(mat);
      }
    });
    while (this.stageGroup.children.length > 0) {
      this.stageGroup.remove(this.stageGroup.children[0]);
    }
  }

  private disposeMaterial(mat: THREE.Material): void {
    const anyMat = mat as THREE.MeshStandardMaterial & { map?: THREE.Texture | null };
    if (anyMat.map) anyMat.map.dispose();
    mat.dispose();
  }

  renderStep(sceneType: SceneType, step: SimStep): void {
    this.clearStage();
    const s = step.state ?? {};
    switch (sceneType) {
      case 'robotCards':
        this.buildRobotCards(s);
        break;
      case 'typewriter':
        this.buildTypewriter(s);
        break;
      case 'variableBoxes':
        this.buildVariableBoxes(s);
        break;
      case 'branchTrack':
        this.buildBranchTrack(s);
        break;
      case 'numberLine':
        this.buildNumberLine(s);
        break;
      case 'arrayTape':
        this.buildArrayTape(s);
        break;
      case 'gridCubes':
        this.buildGridCubes(s);
        break;
      case 'cabinetMachine':
        this.buildCabinetMachine(s);
        break;
      case 'turtlePaper':
        this.buildTurtlePaper(s);
        break;
    }
  }

  private addMesh(geo: THREE.BufferGeometry, color: number | string, pos: [number, number, number], opts?: { opacity?: number; metalness?: number; roughness?: number; emissive?: number | string }): THREE.Mesh {
    const mat = new THREE.MeshStandardMaterial({
      color,
      roughness: opts?.roughness ?? 0.45,
      metalness: opts?.metalness ?? 0.12,
      transparent: opts?.opacity !== undefined && opts.opacity < 1,
      opacity: opts?.opacity ?? 1,
      emissive: opts?.emissive ? new THREE.Color(opts.emissive) : new THREE.Color(0x000000),
      emissiveIntensity: opts?.emissive ? 0.35 : 0
    });
    const mesh = new THREE.Mesh(geo, mat);
    mesh.position.set(pos[0], pos[1], pos[2]);
    mesh.castShadow = true;
    mesh.receiveShadow = true;
    this.stageGroup.add(mesh);
    return mesh;
  }

  private buildRobotCards(s: Record<string, unknown>): void {
    if (s.mode === 'race') {
      const fast = Number(s.fast ?? 0);
      const slow = Number(s.slow ?? 0);
      const fastMax = Math.max(1, Number(s.fastMax ?? 8));
      const slowMax = Math.max(1, Number(s.slowMax ?? 64));

      // Two tracks
      this.addMesh(new THREE.BoxGeometry(8, 0.12, 1.3), 0xdbeafe, [0, 0.06, -1.1]);
      this.addMesh(new THREE.BoxGeometry(8, 0.12, 1.3), 0xfee2e2, [0, 0.06, 1.1]);

      const fastX = -3.4 + (fast / fastMax) * 6.8;
      const slowX = -3.4 + (slow / slowMax) * 6.8;

      const r1 = this.addMesh(new THREE.BoxGeometry(0.8, 0.9, 0.8), 0x2563eb, [fastX, 0.55, -1.1]);
      const r2 = this.addMesh(new THREE.BoxGeometry(0.8, 0.9, 0.8), 0xdc2626, [slowX, 0.55, 1.1]);
      this.activeAnimated.push((t) => {
        r1.position.y = 0.55 + Math.sin(t * 5) * 0.06;
        r2.position.y = 0.55 + Math.cos(t * 5) * 0.06;
      });

      const lbl1 = makeTextSprite(`O(n): ${fast} bước`, { bg: '#1d4ed8', color: '#fff', width: 280, height: 76, scale: 0.85 });
      lbl1.position.set(fastX, 1.65, -1.1);
      this.stageGroup.add(lbl1);

      const lbl2 = makeTextSprite(`O(n²): ${slow} bước`, { bg: '#b91c1c', color: '#fff', width: 280, height: 76, scale: 0.85 });
      lbl2.position.set(slowX, 1.65, 1.1);
      this.stageGroup.add(lbl2);
      return;
    }

    const cards = (Array.isArray(s.cards) ? s.cards : []) as string[];
    const activeIndex = Number(s.activeIndex ?? 0);
    const spacing = Math.min(1.85, 8.2 / Math.max(cards.length, 1));
    const startX = -((cards.length - 1) * spacing) / 2;

    cards.forEach((txt, i) => {
      const x = startX + i * spacing;
      const isActive = i === activeIndex;
      const isDone = i < activeIndex;
      const color = isActive ? 0xf59e0b : isDone ? 0x10b981 : 0xfef3c7;
      this.addMesh(new THREE.BoxGeometry(1.3, 0.18, 1.8), color, [x, 0.1, 0.6]);
      const sp = makeTextSprite(`${i + 1}. ${txt}`, {
        bg: isActive ? '#fef3c7' : '#ffffff',
        border: isActive ? '#d97706' : '#cbd5e1',
        color: '#0f172a',
        fontSize: 22,
        width: 260,
        height: 90,
        scale: 0.72
      });
      sp.position.set(x, isActive ? 1.15 : 0.75, 0.6);
      this.stageGroup.add(sp);
    });

    // Cute 3D robot hovering behind the active card
    const rx = startX + clampIdx(activeIndex, cards.length) * spacing;
    const robot = new THREE.Group();
    const body = this.addMesh(new THREE.BoxGeometry(0.85, 0.95, 0.7), 0x2563eb, [rx, 0.7, -1.35]);
    const head = this.addMesh(new THREE.BoxGeometry(0.65, 0.55, 0.6), 0x60a5fa, [rx, 1.5, -1.35]);
    const eyeL = this.addMesh(new THREE.SphereGeometry(0.08, 12, 12), 0xfef08a, [rx - 0.16, 1.52, -1.03], { emissive: 0xfacc15 });
    const eyeR = this.addMesh(new THREE.SphereGeometry(0.08, 12, 12), 0xfef08a, [rx + 0.16, 1.52, -1.03], { emissive: 0xfacc15 });
    this.stageGroup.add(robot);
    this.activeAnimated.push((t) => {
      const bob = Math.sin(t * 4) * 0.08;
      body.position.y = 0.7 + bob;
      head.position.y = 1.5 + bob;
      eyeL.position.y = 1.52 + bob;
      eyeR.position.y = 1.52 + bob;
    });
  }

  private buildTypewriter(s: Record<string, unknown>): void {
    const printed = (Array.isArray(s.printed) ? s.printed : []) as string[];
    // Vintage typewriter body
    this.addMesh(new THREE.BoxGeometry(4.4, 1.0, 2.8), 0x1e3a8a, [0, 0.5, 0.4]);
    this.addMesh(new THREE.CylinderGeometry(0.32, 0.32, 4.1, 20), 0x334155, [0, 1.2, -0.5]).rotation.z = Math.PI / 2;

    // Keys row
    for (let r = 0; r < 2; r++) {
      for (let c = -3; c <= 3; c++) {
        this.addMesh(new THREE.CylinderGeometry(0.16, 0.18, 0.14, 12), 0xf8fafc, [c * 0.5, 1.05 - r * 0.12, 0.8 + r * 0.45]);
      }
    }

    // Paper sheet rising up as lines print
    const paperH = 1.2 + printed.length * 0.45;
    this.addMesh(new THREE.BoxGeometry(3.4, paperH, 0.08), 0xfffef7, [0, 1.2 + paperH / 2, -0.65]);

    printed.forEach((line, i) => {
      const sp = makeTextSprite(line, { bg: 'transparent', color: '#0f172a', fontSize: 26, width: 420, height: 64, scale: 0.52 });
      sp.position.set(0, 1.65 + (printed.length - 1 - i) * 0.42, -0.52);
      this.stageGroup.add(sp);
    });
  }

  private buildVariableBoxes(s: Record<string, unknown>): void {
    const mode = String(s.mode ?? 'boxes');

    if (mode === 'types') {
      const bins = ['int', 'float', 'str', 'bool'];
      const colors = [0x2563eb, 0x0d9488, 0xd97706, 0x7c3aed];
      const active = s.activeItem as { raw: string; type: string } | undefined;

      // Conveyor belt
      this.addMesh(new THREE.BoxGeometry(7.8, 0.25, 1.2), 0x475569, [0, 0.15, -1.35]);

      bins.forEach((b, i) => {
        const x = -3.0 + i * 2.0;
        const isHit = active?.type === b;
        this.addMesh(new THREE.BoxGeometry(1.5, isHit ? 1.15 : 0.9, 1.4), colors[i], [x, isHit ? 0.58 : 0.45, 0.9], {
          emissive: isHit ? colors[i] : undefined
        });
        const lbl = makeTextSprite(b, { bg: '#ffffff', color: '#0f172a', fontSize: 32, width: 180, height: 70, scale: 0.72 });
        lbl.position.set(x, 1.65, 0.9);
        this.stageGroup.add(lbl);
      });

      if (active) {
        const targetIdx = Math.max(0, bins.indexOf(active.type));
        const tx = -3.0 + targetIdx * 2.0;
        const cube = this.addMesh(new THREE.BoxGeometry(0.95, 0.95, 0.95), colors[targetIdx], [tx, 2.3, -0.2]);
        const sp = makeTextSprite(active.raw, { bg: '#fef08a', border: '#ca8a04', color: '#0f172a', fontSize: 32, width: 220, height: 80, scale: 0.78 });
        sp.position.set(tx, 3.2, -0.2);
        this.stageGroup.add(sp);
        this.activeAnimated.push((t) => {
          cube.rotation.y = t * 1.4;
          cube.position.y = 2.2 + Math.sin(t * 3.5) * 0.15;
        });
      }
      return;
    }

    if (mode === 'vending') {
      // Vending machine cabinet
      this.addMesh(new THREE.BoxGeometry(2.8, 3.4, 2.0), 0x0f766e, [-1.4, 1.7, 0]);
      this.addMesh(new THREE.BoxGeometry(2.1, 1.4, 0.12), 0xe0f2fe, [-1.4, 2.35, 1.02]);
      const inputs = (Array.isArray(s.inputs) ? s.inputs : []) as string[];
      const receipt = (Array.isArray(s.receipt) ? s.receipt : []) as string[];

      const inLbl = makeTextSprite(inputs.join('\n') || 'input()', { bg: '#fef3c7', border: '#d97706', fontSize: 24, width: 320, height: 110, scale: 1.0 });
      inLbl.position.set(-1.4, 2.35, 1.35);
      this.stageGroup.add(inLbl);

      // Output receipt card
      if (receipt.length > 0) {
        this.addMesh(new THREE.BoxGeometry(2.8, 1.8, 0.12), 0xfffef5, [2.1, 1.35, 0.2]);
        const outLbl = makeTextSprite(receipt.join('\n'), { bg: '#ffffff', border: '#0d9488', fontSize: 22, width: 380, height: 120, scale: 1.05 });
        outLbl.position.set(2.1, 1.4, 0.45);
        this.stageGroup.add(outLbl);
      }
      return;
    }

    if (mode === 'candy') {
      const plates = Number(s.plates ?? 5);
      const perPlate = Number(s.perPlate ?? 0);
      const rem = Number(s.remainder ?? 0);
      const spacing = Math.min(1.85, 8.2 / Math.max(plates, 1));
      const startX = -((plates - 1) * spacing) / 2;

      for (let i = 0; i < plates; i++) {
        const x = startX + i * spacing;
        this.addMesh(new THREE.CylinderGeometry(0.68, 0.55, 0.16, 20), 0xf8fafc, [x, 0.1, -0.4]);
        for (let c = 0; c < Math.min(perPlate, 6); c++) {
          const angle = (c / Math.max(perPlate, 1)) * Math.PI * 2;
          const rad = perPlate === 1 ? 0 : 0.28;
          this.addMesh(new THREE.SphereGeometry(0.16, 14, 14), 0xf59e0b, [
            x + Math.cos(angle) * rad,
            0.32 + Math.floor(c / 4) * 0.24,
            -0.4 + Math.sin(angle) * rad
          ]);
        }
        const lbl = makeTextSprite(`Đĩa ${i + 1}: ${perPlate}`, { bg: '#dbeafe', fontSize: 22, width: 180, height: 64, scale: 0.62 });
        lbl.position.set(x, 1.15, -0.4);
        this.stageGroup.add(lbl);
      }

      // Remainder tray in front
      this.addMesh(new THREE.BoxGeometry(3.4, 0.18, 1.1), 0xfee2e2, [0, 0.1, 1.7]);
      for (let r = 0; r < Math.min(rem, 8); r++) {
        this.addMesh(new THREE.SphereGeometry(0.18, 14, 14), 0xef4444, [-1.2 + r * 0.35, 0.36, 1.7]);
      }
      const remLbl = makeTextSprite(`Phần dư (%): ${rem}`, { bg: '#fee2e2', border: '#dc2626', color: '#991b1b', fontSize: 26, width: 260, height: 70, scale: 0.72 });
      remLbl.position.set(0, 1.05, 1.7);
      this.stageGroup.add(remLbl);
      return;
    }

    if (mode === 'scope') {
      const globalVars = (Array.isArray(s.globalVars) ? s.globalVars : []) as Array<{ name: string; value: string }>;
      const localVars = (Array.isArray(s.localVars) ? s.localVars : []) as Array<{ name: string; value: string }>;
      const activeRoom = String(s.activeRoom ?? 'global');

      // Global glass room
      this.addMesh(new THREE.BoxGeometry(3.6, 2.5, 2.4), 0x93c5fd, [-2.2, 1.25, 0], { opacity: activeRoom === 'global' ? 0.42 : 0.2 });
      const gTitle = makeTextSprite('Phòng Toàn cục (Global)', { bg: '#1d4ed8', color: '#fff', fontSize: 22, width: 300, height: 64, scale: 0.75 });
      gTitle.position.set(-2.2, 2.9, 0);
      this.stageGroup.add(gTitle);

      globalVars.forEach((v) => {
        this.addMesh(new THREE.BoxGeometry(1.1, 1.1, 1.1), 0x2563eb, [-2.2, 0.7, 0]);
        const sp = makeTextSprite(`${v.name} = ${v.value}`, { bg: '#ffffff', border: '#1d4ed8', fontSize: 28, width: 220, height: 74, scale: 0.78 });
        sp.position.set(-2.2, 1.65, 0);
        this.stageGroup.add(sp);
      });

      // Local glass room
      this.addMesh(new THREE.BoxGeometry(3.6, 2.5, 2.4), 0x6ee7b7, [2.2, 1.25, 0], { opacity: localVars.length > 0 ? 0.48 : 0.14 });
      const lTitle = makeTextSprite('Phòng Cục bộ (Local)', { bg: '#059669', color: '#fff', fontSize: 22, width: 300, height: 64, scale: 0.75 });
      lTitle.position.set(2.2, 2.9, 0);
      this.stageGroup.add(lTitle);

      localVars.forEach((v) => {
        this.addMesh(new THREE.BoxGeometry(1.1, 1.1, 1.1), 0x10b981, [2.2, 0.7, 0]);
        const sp = makeTextSprite(`${v.name} = ${v.value}`, { bg: '#fef08a', border: '#059669', fontSize: 28, width: 220, height: 74, scale: 0.78 });
        sp.position.set(2.2, 1.65, 0);
        this.stageGroup.add(sp);
      });
      return;
    }

    if (mode === 'trace') {
      const rows = (Array.isArray(s.rows) ? s.rows : []) as Array<{ step: number; var: string; val: string; status: string }>;
      this.addMesh(new THREE.BoxGeometry(6.6, 3.0, 0.2), 0x1e293b, [0, 1.6, -0.5]);
      rows.forEach((r, idx) => {
        const bg = r.status === 'error' ? '#fee2e2' : r.status === 'safe' ? '#dcfce7' : '#f8fafc';
        const border = r.status === 'error' ? '#dc2626' : r.status === 'safe' ? '#16a34a' : '#94a3b8';
        const sp = makeTextSprite(`Bước ${r.step}: ${r.var} = ${r.val}`, { bg, border, fontSize: 24, width: 460, height: 72, scale: 0.72 });
        sp.position.set(0, 2.35 - idx * 0.95, 0.05);
        this.stageGroup.add(sp);
      });
      return;
    }

    // Default variable boxes (Bài 1.1)
    const boxes = (Array.isArray(s.boxes) ? s.boxes : []) as Array<{ name: string; value: string; highlight?: boolean }>;
    const spacing = 3.0;
    const startX = -((boxes.length - 1) * spacing) / 2;
    boxes.forEach((b, i) => {
      const x = startX + i * spacing;
      const boxMesh = this.addMesh(new THREE.BoxGeometry(1.8, 1.2, 1.6), b.highlight ? 0xf59e0b : 0x3b82f6, [x, 0.65, 0], {
        emissive: b.highlight ? 0xd97706 : undefined
      });
      const valCube = this.addMesh(new THREE.BoxGeometry(0.95, 0.95, 0.95), 0xfef08a, [x, 1.85, 0]);
      this.activeAnimated.push((t) => {
        valCube.position.y = 1.85 + Math.sin(t * 3 + i) * 0.12;
        if (b.highlight) boxMesh.rotation.y = Math.sin(t * 2) * 0.08;
      });
      const nameLbl = makeTextSprite(`Hộp ${b.name}`, { bg: '#0f172a', color: '#fff', fontSize: 28, width: 200, height: 68, scale: 0.68 });
      nameLbl.position.set(x, 0.65, 1.15);
      this.stageGroup.add(nameLbl);

      const valLbl = makeTextSprite(b.value, { bg: '#fef9c3', border: '#ca8a04', color: '#0f172a', fontSize: 34, width: 180, height: 78, scale: 0.75 });
      valLbl.position.set(x, 2.75, 0);
      this.stageGroup.add(valLbl);
    });
  }

  private buildBranchTrack(s: Record<string, unknown>): void {
    const mode = String(s.mode ?? 'train');
    if (mode === 'circuit') {
      const a = Boolean(s.a);
      const b = Boolean(s.b);
      const lampOn = Boolean(s.lampOn);
      // Circuit board
      this.addMesh(new THREE.BoxGeometry(7.2, 0.25, 3.6), 0x1e293b, [0, 0.14, 0]);
      // Switch A & B
      this.addMesh(new THREE.BoxGeometry(1.1, 0.5, 0.9), a ? 0x16a34a : 0xdc2626, [-2.2, 0.5, 0]);
      this.addMesh(new THREE.BoxGeometry(1.1, 0.5, 0.9), b ? 0x16a34a : 0xdc2626, [0, 0.5, 0]);
      const lblA = makeTextSprite(`A: ${a ? 'True' : 'False'}`, { bg: a ? '#dcfce7' : '#fee2e2', fontSize: 26, width: 200, height: 68, scale: 0.68 });
      lblA.position.set(-2.2, 1.35, 0);
      this.stageGroup.add(lblA);
      const lblB = makeTextSprite(`B: ${b ? 'True' : 'False'}`, { bg: b ? '#dcfce7' : '#fee2e2', fontSize: 26, width: 200, height: 68, scale: 0.68 });
      lblB.position.set(0, 1.35, 0);
      this.stageGroup.add(lblB);

      // Lamp bulb
      const bulb = this.addMesh(new THREE.SphereGeometry(0.62, 24, 24), lampOn ? 0xfef08a : 0x64748b, [2.4, 1.0, 0], {
        emissive: lampOn ? 0xfacc15 : undefined
      });
      if (lampOn) {
        this.activeAnimated.push((t) => {
          bulb.scale.setScalar(1 + Math.sin(t * 6) * 0.05);
        });
      }
      const lampLbl = makeTextSprite(lampOn ? 'ĐÈN SÁNG (True)' : 'ĐÈN TẮT (False)', {
        bg: lampOn ? '#fef08a' : '#e2e8f0',
        fontSize: 24,
        width: 260,
        height: 68,
        scale: 0.72
      });
      lampLbl.position.set(2.4, 2.15, 0);
      this.stageGroup.add(lampLbl);
      return;
    }

    if (mode === 'chute') {
      const tiers = (Array.isArray(s.tiers) ? s.tiers : ['Giỏi', 'Khá', 'TB', 'Chưa đạt']) as string[];
      const matched = Number(s.matchedTier ?? -1);
      const checked = Number(s.checkedTier ?? -1);
      const score = Number(s.score ?? 7.5);

      tiers.forEach((lbl, i) => {
        const y = 2.8 - i * 0.85;
        const x = -2.2 + i * 1.45;
        const isMatch = i === matched;
        const isChecked = i <= checked;
        this.addMesh(new THREE.BoxGeometry(1.5, 0.22, 1.2), isMatch ? 0x10b981 : isChecked ? 0xf59e0b : 0x94a3b8, [x, y, 0]);
        const sp = makeTextSprite(lbl, {
          bg: isMatch ? '#dcfce7' : '#ffffff',
          border: isMatch ? '#16a34a' : '#cbd5e1',
          fontSize: 20,
          width: 240,
          height: 64,
          scale: 0.62
        });
        sp.position.set(x, y + 0.6, 0.45);
        this.stageGroup.add(sp);
      });

      const ballIdx = matched >= 0 ? matched : Math.max(0, checked);
      const bx = -2.2 + ballIdx * 1.45;
      const by = (matched >= 0 ? 2.8 - matched * 0.85 : 3.2 - Math.max(0, checked) * 0.85) + 0.45;
      const ball = this.addMesh(new THREE.SphereGeometry(0.32, 20, 20), 0x2563eb, [bx, by, 0]);
      this.activeAnimated.push((t) => {
        ball.position.y = by + Math.sin(t * 5) * 0.08;
      });
      const bLbl = makeTextSprite(`${score}`, { bg: '#1d4ed8', color: '#fff', fontSize: 28, width: 120, height: 64, scale: 0.55 });
      bLbl.position.set(bx, by + 0.65, 0);
      this.stageGroup.add(bLbl);
      return;
    }

    // Train on Y-junction railway (if / else)
    const progress = Number(s.progress ?? 0.2);
    const branch = String(s.branch ?? 'none');
    const score = Number(s.score ?? 7);

    // Main track
    this.addMesh(new THREE.BoxGeometry(3.4, 0.14, 0.8), 0x64748b, [-2.2, 0.08, 0]);
    // Left branch (if: Đỗ)
    const leftTrack = this.addMesh(new THREE.BoxGeometry(3.6, 0.14, 0.8), branch === 'left' ? 0x10b981 : 0x94a3b8, [1.8, 0.08, -1.25]);
    leftTrack.rotation.y = 0.34;
    // Right branch (else: Chưa đỗ)
    const rightTrack = this.addMesh(new THREE.BoxGeometry(3.6, 0.14, 0.8), branch === 'right' ? 0xf97316 : 0x94a3b8, [1.8, 0.08, 1.25]);
    rightTrack.rotation.y = -0.34;

    const l1 = makeTextSprite('Nhánh if (Đúng)\n"Đỗ!"', { bg: '#dcfce7', border: '#16a34a', fontSize: 22, width: 250, height: 84, scale: 0.78 });
    l1.position.set(3.2, 1.2, -1.9);
    this.stageGroup.add(l1);

    const l2 = makeTextSprite('Nhánh else (Sai)\n"Cố gắng thêm!"', { bg: '#ffedd5', border: '#ea580c', fontSize: 22, width: 250, height: 84, scale: 0.78 });
    l2.position.set(3.2, 1.2, 1.9);
    this.stageGroup.add(l2);

    // Train engine position
    let tx = -3.2 + progress * 5.6;
    let tz = 0;
    if (progress > 0.5) {
      const k = (progress - 0.5) * 2;
      tz = branch === 'left' ? -k * 1.6 : branch === 'right' ? k * 1.6 : 0;
    }
    this.addMesh(new THREE.BoxGeometry(1.4, 0.85, 0.78), 0x2563eb, [tx, 0.55, tz]);
    this.addMesh(new THREE.CylinderGeometry(0.16, 0.18, 0.45, 12), 0x0f172a, [tx + 0.42, 1.15, tz]);
    const tLbl = makeTextSprite(`diem = ${score}`, { bg: '#fef08a', border: '#ca8a04', fontSize: 24, width: 200, height: 64, scale: 0.65 });
    tLbl.position.set(tx, 1.75, tz);
    this.stageGroup.add(tLbl);
  }

  private buildNumberLine(s: Record<string, unknown>): void {
    const mode = String(s.mode ?? 'jump');

    if (mode === 'marbles') {
      const total = Number(s.total ?? 0);
      const maxTotal = Math.max(1, Number(s.maxTotal ?? 15));
      const fillRatio = Math.min(1, total / maxTotal);

      // Transparent cylinder tube
      this.addMesh(new THREE.CylinderGeometry(1.0, 1.0, 3.2, 24), 0xbae6fd, [0, 1.65, 0], { opacity: 0.32 });
      // Marbles inside
      const count = Math.min(total, 18);
      for (let k = 0; k < count; k++) {
        const layer = Math.floor(k / 3);
        const angle = ((k % 3) / 3) * Math.PI * 2 + layer * 0.5;
        this.addMesh(new THREE.SphereGeometry(0.24, 14, 14), k % 2 === 0 ? 0xf59e0b : 0x3b82f6, [
          Math.cos(angle) * 0.42,
          0.32 + layer * 0.44,
          Math.sin(angle) * 0.42
        ]);
      }
      const sp = makeTextSprite(`tong = ${total}\n(${Math.round(fillRatio * 100)}%)`, { bg: '#fef3c7', border: '#d97706', fontSize: 28, width: 250, height: 96, scale: 0.95 });
      sp.position.set(2.5, 1.9, 0);
      this.stageGroup.add(sp);
      return;
    }

    if (mode === 'wheel') {
      const angle = Number(s.angle ?? 0);
      const greenLight = Boolean(s.greenLight);
      const dem = Number(s.dem ?? 0);

      const wheel = new THREE.Group();
      const rim = new THREE.Mesh(
        new THREE.TorusGeometry(1.5, 0.22, 16, 36),
        new THREE.MeshStandardMaterial({ color: 0x3b82f6, roughness: 0.4 })
      );
      wheel.add(rim);
      for (let k = 0; k < 6; k++) {
        const spoke = new THREE.Mesh(
          new THREE.BoxGeometry(0.14, 2.9, 0.14),
          new THREE.MeshStandardMaterial({ color: 0x93c5fd })
        );
        spoke.rotation.z = (k * Math.PI) / 6;
        wheel.add(spoke);
      }
      wheel.position.set(-1.1, 1.8, 0);
      wheel.rotation.z = (-angle * Math.PI) / 180;
      this.stageGroup.add(wheel);

      // Traffic light
      this.addMesh(new THREE.BoxGeometry(1.0, 2.0, 0.8), 0x1e293b, [2.3, 1.2, 0]);
      this.addMesh(new THREE.SphereGeometry(0.32, 16, 16), greenLight ? 0x22c55e : 0x334155, [2.3, 1.6, 0.42], {
        emissive: greenLight ? 0x22c55e : undefined
      });
      this.addMesh(new THREE.SphereGeometry(0.32, 16, 16), !greenLight ? 0xef4444 : 0x334155, [2.3, 0.85, 0.42], {
        emissive: !greenLight ? 0xef4444 : undefined
      });

      const sp = makeTextSprite(`dem = ${dem}\n${greenLight ? 'Đèn XANH (Lặp)' : 'Đèn ĐỎ (Dừng)'}`, {
        bg: greenLight ? '#dcfce7' : '#fee2e2',
        fontSize: 22,
        width: 270,
        height: 86,
        scale: 0.82
      });
      sp.position.set(2.3, 2.75, 0);
      this.stageGroup.add(sp);
      return;
    }

    if (mode === 'clock') {
      const rows = Math.max(1, Number(s.rows ?? 3));
      const cols = Math.max(1, Number(s.cols ?? 4));
      const r = Number(s.r ?? 0);
      const c = Number(s.c ?? 0);

      // Clock face
      const face = this.addMesh(new THREE.CylinderGeometry(1.8, 1.8, 0.25, 32), 0xffffff, [-2.0, 1.9, 0]);
      face.rotation.x = Math.PI / 2;
      // Hour hand (outer loop)
      const hAngle = -((r / rows) * Math.PI * 2);
      const hHand = this.addMesh(new THREE.BoxGeometry(0.16, 1.0, 0.12), 0x1d4ed8, [-2.0 + Math.sin(-hAngle) * 0.4, 1.9 + Math.cos(-hAngle) * 0.4, 0.2]);
      hHand.rotation.z = hAngle;
      // Minute hand (inner loop)
      const mAngle = -((c / cols) * Math.PI * 2);
      const mHand = this.addMesh(new THREE.BoxGeometry(0.1, 1.45, 0.12), 0xdc2626, [-2.0 + Math.sin(-mAngle) * 0.55, 1.9 + Math.cos(-mAngle) * 0.55, 0.32]);
      mHand.rotation.z = mAngle;

      // Star grid on right
      for (let rr = 0; rr < rows; rr++) {
        for (let cc = 0; cc < cols; cc++) {
          const filled = rr + 1 < r || (rr + 1 === r && cc + 1 <= c);
          this.addMesh(
            new THREE.OctahedronGeometry(0.24),
            filled ? 0xf59e0b : 0xe2e8f0,
            [1.0 + cc * 0.72, 2.6 - rr * 0.72, 0],
            { emissive: filled ? 0xd97706 : undefined }
          );
        }
      }
      return;
    }

    // Default: jumping character on number line (Bài 3.1)
    const minTick = Number(s.minTick ?? 0);
    const maxTick = Number(s.maxTick ?? 6);
    const stop = Number(s.stop ?? 6);
    const current = s.current as number | null;
    const visited = (Array.isArray(s.visited) ? s.visited : []) as number[];

    const count = Math.max(2, maxTick - minTick + 1);
    const spacing = Math.min(1.15, 8.6 / Math.max(count - 1, 1));
    const startX = -((count - 1) * spacing) / 2;

    // Axis beam
    this.addMesh(new THREE.BoxGeometry((count - 1) * spacing + 0.9, 0.18, 0.55), 0x334155, [0, 0.1, 0]);

    for (let v = minTick; v <= maxTick; v++) {
      const idx = v - minTick;
      const x = startX + idx * spacing;
      const isStop = v === stop;
      const isCur = v === current;
      const isVis = visited.includes(v);

      const padColor = isCur ? 0xf59e0b : isStop ? 0xef4444 : isVis ? 0x10b981 : 0xcbd5e1;
      this.addMesh(new THREE.CylinderGeometry(0.32, 0.35, 0.22, 16), padColor, [x, 0.24, 0], {
        emissive: isCur ? 0xd97706 : undefined
      });
      const lbl = makeTextSprite(isStop ? `${v}\n(dừng)` : String(v), {
        bg: isCur ? '#fef08a' : isStop ? '#fee2e2' : '#ffffff',
        color: isStop ? '#b91c1c' : '#0f172a',
        fontSize: isStop ? 20 : 28,
        width: 120,
        height: 70,
        scale: 0.56
      });
      lbl.position.set(x, 0.9, 0.72);
      this.stageGroup.add(lbl);

      if (isCur) {
        const hero = this.addMesh(new THREE.ConeGeometry(0.36, 0.9, 16), 0x2563eb, [x, 1.1, 0]);
        const head = this.addMesh(new THREE.SphereGeometry(0.28, 16, 16), 0x60a5fa, [x, 1.75, 0]);
        this.activeAnimated.push((t) => {
          const hop = Math.abs(Math.sin(t * 5)) * 0.32;
          hero.position.y = 1.0 + hop;
          head.position.y = 1.65 + hop;
        });
      }
    }
  }

  private buildArrayTape(s: Record<string, unknown>): void {
    const mode = String(s.mode ?? 'sort');

    if (mode === 'caesar') {
      const shift = Number(s.shift ?? 3);
      const fromChar = String(s.fromChar ?? '');
      const toChar = String(s.toChar ?? '');
      const encoded = String(s.encoded ?? '');

      // Outer ring & rotating inner ring
      const outer = this.addMesh(new THREE.TorusGeometry(2.1, 0.24, 16, 40), 0x1e40af, [0, 1.75, 0]);
      const inner = this.addMesh(new THREE.TorusGeometry(1.4, 0.22, 16, 40), 0xd97706, [0, 1.75, 0.15]);
      inner.rotation.z = -(shift / 26) * Math.PI * 2;
      outer.rotation.x = 0.25;
      inner.rotation.x = 0.25;

      const centerLbl = makeTextSprite(
        fromChar ? `${fromChar} → ${toChar}\n(+${shift})\nKQ: ${encoded}` : `Dịch k = +${shift}`,
        { bg: '#fef3c7', border: '#d97706', fontSize: 24, width: 280, height: 120, scale: 1.05 }
      );
      centerLbl.position.set(0, 1.75, 0.85);
      this.stageGroup.add(centerLbl);
      return;
    }

    if (mode === 'slice') {
      const chars = (Array.isArray(s.chars) ? s.chars : []) as string[];
      const range = (Array.isArray(s.highlightRange) ? s.highlightRange : [-1, -1]) as number[];
      const hiIdx = (Array.isArray(s.highlightIndices) ? s.highlightIndices : []) as number[];
      const spacing = Math.min(1.15, 8.4 / Math.max(chars.length, 1));
      const startX = -((chars.length - 1) * spacing) / 2;

      chars.forEach((ch, i) => {
        const x = startX + i * spacing;
        const selected = (i >= range[0] && i < range[1]) || hiIdx.includes(i);
        this.addMesh(new THREE.SphereGeometry(0.42, 20, 20), selected ? 0xf59e0b : 0x3b82f6, [x, selected ? 1.45 : 1.0, 0], {
          emissive: selected ? 0xd97706 : undefined
        });
        const sp = makeTextSprite(`${ch}\n[${i}]`, {
          bg: selected ? '#fef08a' : '#ffffff',
          fontSize: 26,
          width: 120,
          height: 80,
          scale: 0.62
        });
        sp.position.set(x, selected ? 2.3 : 1.85, 0);
        this.stageGroup.add(sp);
      });
      return;
    }

    if (mode === 'lockers' || mode === 'scan') {
      const items = (Array.isArray(s.items) ? s.items : []) as unknown[];
      const active = Number(s.active ?? s.scanIdx ?? -1);
      const bestIdx = Number(s.bestIdx ?? -1);
      const alias = Boolean(s.alias);
      const spacing = Math.min(1.4, 8.4 / Math.max(items.length, 1));
      const startX = -((items.length - 1) * spacing) / 2;

      items.forEach((val, i) => {
        const x = startX + i * spacing;
        const isAct = i === active;
        const isBest = mode === 'scan' && i === bestIdx;
        const col = isAct ? 0xf59e0b : isBest ? 0x10b981 : 0x60a5fa;
        this.addMesh(new THREE.BoxGeometry(0.95, 1.15, 0.95), col, [x, 0.65, 0], {
          emissive: isAct ? 0xd97706 : undefined
        });
        const sp = makeTextSprite(`${String(val)}\n[${i}]`, {
          bg: isAct ? '#fef08a' : '#ffffff',
          fontSize: 24,
          width: 150,
          height: 80,
          scale: 0.66
        });
        sp.position.set(x, 1.8, 0);
        this.stageGroup.add(sp);
      });

      if (alias) {
        const aLbl = makeTextSprite('Nhãn a ↘   ↙ Nhãn b\n(Cùng trỏ 1 danh sách!)', {
          bg: '#fee2e2',
          border: '#dc2626',
          color: '#991b1b',
          fontSize: 22,
          width: 360,
          height: 90,
          scale: 0.92
        });
        aLbl.position.set(0, 3.0, 0);
        this.stageGroup.add(aLbl);
      }
      return;
    }

    if (mode === 'search') {
      const items = (Array.isArray(s.items) ? s.items : []) as number[];
      const low = Number(s.low ?? 0);
      const high = Number(s.high ?? items.length - 1);
      const mid = Number(s.mid ?? -1);
      const found = Number(s.found ?? -1);
      const spacing = Math.min(1.05, 8.6 / Math.max(items.length, 1));
      const startX = -((items.length - 1) * spacing) / 2;

      items.forEach((val, i) => {
        const x = startX + i * spacing;
        const eliminated = i < low || i > high;
        const isFound = i === found;
        const isMid = i === mid;
        const color = isFound ? 0x10b981 : isMid ? 0xf59e0b : eliminated ? 0x94a3b8 : 0x3b82f6;
        this.addMesh(new THREE.BoxGeometry(0.75, 1.25, 0.16), color, [x, eliminated ? 0.55 : 0.95, 0], {
          opacity: eliminated ? 0.35 : 1,
          emissive: isFound || isMid ? color : undefined
        });
        const sp = makeTextSprite(`${val}`, {
          bg: isFound ? '#dcfce7' : isMid ? '#fef08a' : eliminated ? '#e2e8f0' : '#ffffff',
          fontSize: 28,
          width: 110,
          height: 64,
          scale: 0.54
        });
        sp.position.set(x, eliminated ? 1.45 : 1.95, 0.2);
        this.stageGroup.add(sp);
      });
      return;
    }

    // Default: Bubble sort test tubes & laser beam!
    const items = (Array.isArray(s.items) ? s.items : [5, 1, 4, 2, 8]) as number[];
    const compare = (Array.isArray(s.compare) ? s.compare : [-1, -1]) as number[];
    const swapped = Boolean(s.swapped);
    const sortedFrom = Number(s.sortedFrom ?? items.length);
    const maxVal = Math.max(1, ...items);
    const spacing = Math.min(1.35, 8.2 / Math.max(items.length, 1));
    const startX = -((items.length - 1) * spacing) / 2;

    items.forEach((val, i) => {
      const x = startX + i * spacing;
      const h = 0.65 + (val / maxVal) * 2.4;
      const isCmp = i === compare[0] || i === compare[1];
      const isSorted = i >= sortedFrom;
      const liquidColor = isCmp ? (swapped ? 0xef4444 : 0xf59e0b) : isSorted ? 0x10b981 : 0x38bdf8;

      // Glass outer tube
      this.addMesh(new THREE.CylinderGeometry(0.36, 0.36, 3.25, 18), 0xe2e8f0, [x, 1.65, 0], { opacity: 0.28 });
      // Liquid column inside
      this.addMesh(new THREE.CylinderGeometry(0.28, 0.28, h, 18), liquidColor, [x, h / 2 + 0.06, 0], {
        emissive: isCmp ? liquidColor : undefined
      });
      const sp = makeTextSprite(String(val), {
        bg: isCmp ? '#fef08a' : isSorted ? '#dcfce7' : '#ffffff',
        fontSize: 28,
        width: 110,
        height: 64,
        scale: 0.56
      });
      sp.position.set(x, 3.65, 0);
      this.stageGroup.add(sp);
    });

    // Laser scanner beam connecting the compared test tubes
    if (compare[0] >= 0 && compare[1] >= 0) {
      const x1 = startX + compare[0] * spacing;
      const x2 = startX + compare[1] * spacing;
      const laser = this.addMesh(new THREE.BoxGeometry(Math.abs(x2 - x1) + 0.6, 0.1, 0.1), swapped ? 0xef4444 : 0xf59e0b, [(x1 + x2) / 2, 2.2, 0.55], {
        emissive: swapped ? 0xef4444 : 0xf59e0b
      });
      this.activeAnimated.push((t) => {
        laser.position.y = 1.6 + Math.sin(t * 6) * 0.65;
      });
    }
  }

  private buildGridCubes(s: Record<string, unknown>): void {
    const mode = String(s.mode ?? 'matrix');
    if (mode === 'sieve') {
      const nums = (Array.isArray(s.nums) ? s.nums : []) as number[];
      const crossed = new Set<number>((Array.isArray(s.crossed) ? s.crossed : []) as number[]);
      const prime = Number(s.prime ?? -1);
      const marking = new Set<number>((Array.isArray(s.marking) ? s.marking : []) as number[]);
      const cols = 6;
      const rows = Math.ceil(nums.length / cols);

      nums.forEach((num, idx) => {
        const r = Math.floor(idx / cols);
        const c = idx % cols;
        const x = (c - (cols - 1) / 2) * 1.15;
        const z = (r - (rows - 1) / 2) * 1.05;
        const isCrossed = crossed.has(num);
        const isPrimeNow = num === prime;
        const isMark = marking.has(num);
        const y = isCrossed ? 0.12 : isPrimeNow ? 0.9 : 0.45;
        const col = isPrimeNow ? 0xf59e0b : isMark ? 0xef4444 : isCrossed ? 0x94a3b8 : 0x10b981;

        this.addMesh(new THREE.BoxGeometry(0.85, isCrossed ? 0.2 : 0.72, 0.85), col, [x, y, z], {
          opacity: isCrossed ? 0.45 : 1,
          emissive: isPrimeNow ? 0xd97706 : undefined
        });
        const sp = makeTextSprite(String(num), {
          bg: isPrimeNow ? '#fef08a' : isCrossed ? 'transparent' : '#ffffff',
          color: isCrossed ? '#475569' : '#0f172a',
          fontSize: 28,
          width: 100,
          height: 64,
          scale: 0.46
        });
        sp.position.set(x, y + 0.58, z);
        this.stageGroup.add(sp);
      });
      return;
    }

    // 2D matrix cubes
    const matrix = (Array.isArray(s.matrix) ? s.matrix : [[8, 9, 7], [10, 8, 9]]) as number[][];
    const active = (Array.isArray(s.active) ? s.active : [-1, -1]) as number[];
    const rows = matrix.length;
    const cols = matrix[0]?.length ?? 1;

    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const x = (c - (cols - 1) / 2) * 1.6;
        const z = (r - (rows - 1) / 2) * 1.6;
        const isAct = r === active[0] && c === active[1];
        this.addMesh(new THREE.BoxGeometry(1.1, isAct ? 1.3 : 0.8, 1.1), isAct ? 0xf59e0b : 0x3b82f6, [x, isAct ? 0.7 : 0.45, z], {
          emissive: isAct ? 0xd97706 : undefined
        });
        const sp = makeTextSprite(`${matrix[r][c]}\n[${r}][${c}]`, {
          bg: isAct ? '#fef08a' : '#ffffff',
          fontSize: 24,
          width: 140,
          height: 80,
          scale: 0.65
        });
        sp.position.set(x, isAct ? 1.85 : 1.3, z);
        this.stageGroup.add(sp);
      }
    }
  }

  private buildCabinetMachine(s: Record<string, unknown>): void {
    const mode = String(s.mode ?? 'cabinet');

    if (mode === 'machine') {
      const inp = String(s.input ?? '');
      const out = String(s.output ?? '');
      const stage = String(s.stage ?? 'idle');

      // Function factory body
      this.addMesh(new THREE.BoxGeometry(2.8, 2.0, 2.0), 0x2563eb, [0, 1.1, 0], {
        emissive: stage === 'process' ? 0x1d4ed8 : undefined
      });
      // Input hopper left
      this.addMesh(new THREE.CylinderGeometry(0.65, 0.35, 1.0, 16), 0xf59e0b, [-2.2, 1.8, 0]);
      // Output chute right
      this.addMesh(new THREE.BoxGeometry(1.4, 0.6, 0.9), 0x10b981, [2.1, 0.7, 0]);

      const title = makeTextSprite('def dien_tich(r)', { bg: '#0f172a', color: '#fff', fontSize: 24, width: 260, height: 68, scale: 0.75 });
      title.position.set(0, 2.55, 0);
      this.stageGroup.add(title);

      if (inp) {
        const inSp = makeTextSprite(`Vào: ${inp}`, { bg: '#fef08a', border: '#d97706', fontSize: 24, width: 200, height: 68, scale: 0.72 });
        inSp.position.set(-2.2, 2.8, 0);
        this.stageGroup.add(inSp);
      }
      if (out) {
        const outSp = makeTextSprite(`return ${out}`, { bg: '#dcfce7', border: '#16a34a', fontSize: 26, width: 240, height: 74, scale: 0.78 });
        outSp.position.set(2.2, 1.65, 0);
        this.stageGroup.add(outSp);
      }
      return;
    }

    if (mode === 'dice') {
      const face = Number(s.face ?? 1);
      const die = this.addMesh(new THREE.BoxGeometry(1.8, 1.8, 1.8), 0xfffef7, [0, 1.35, 0]);
      this.activeAnimated.push((t) => {
        die.rotation.x = Math.sin(t * 2) * 0.25;
        die.rotation.y = t * 0.9;
      });
      const sp = makeTextSprite(`Mặt xúc xắc: ${face}`, { bg: '#fef08a', border: '#d97706', fontSize: 28, width: 260, height: 76, scale: 0.82 });
      sp.position.set(0, 3.0, 0);
      this.stageGroup.add(sp);
      return;
    }

    if (mode === 'hanoi') {
      const pegs = (Array.isArray(s.pegs) ? s.pegs : [[3, 2, 1], [], []]) as number[][];
      const pegNames = ['Cọc A', 'Cọc B', 'Cọc C'];
      const diskColors = [0xef4444, 0xf59e0b, 0x10b981, 0x3b82f6];
      pegs.forEach((stack, pIdx) => {
        const x = (pIdx - 1) * 2.8;
        this.addMesh(new THREE.CylinderGeometry(0.1, 0.1, 2.6, 12), 0x78350f, [x, 1.3, 0]);
        this.addMesh(new THREE.BoxGeometry(2.1, 0.18, 1.4), 0xb45309, [x, 0.1, 0]);
        stack.forEach((diskSize, level) => {
          const radius = 0.35 + diskSize * 0.18;
          this.addMesh(new THREE.CylinderGeometry(radius, radius, 0.32, 24), diskColors[(diskSize - 1) % diskColors.length], [
            x,
            0.36 + level * 0.36,
            0
          ]);
        });
        const lbl = makeTextSprite(pegNames[pIdx], { bg: '#ffffff', fontSize: 24, width: 150, height: 60, scale: 0.62 });
        lbl.position.set(x, 2.95, 0);
        this.stageGroup.add(lbl);
      });
      return;
    }

    if (mode === 'lens') {
      const sample = s.sample as { code: string; err: string; fix: string } | undefined;
      this.addMesh(new THREE.BoxGeometry(5.6, 2.5, 0.18), 0x0f172a, [0, 1.5, -0.4]);
      const codeSp = makeTextSprite(`${sample?.err ?? 'Lỗi'}\n${sample?.code ?? ''}`, {
        bg: '#fee2e2',
        border: '#dc2626',
        color: '#991b1b',
        fontSize: 22,
        width: 440,
        height: 120,
        scale: 1.05
      });
      codeSp.position.set(0, 1.55, 0.05);
      this.stageGroup.add(codeSp);
      // 3D Magnifying glass ring
      const ring = this.addMesh(new THREE.TorusGeometry(0.95, 0.12, 14, 32), 0xf59e0b, [1.5, 1.7, 0.6]);
      this.activeAnimated.push((t) => {
        ring.position.x = Math.sin(t * 1.8) * 1.4;
      });
      return;
    }

    if (mode === 'drawer') {
      const open = Boolean(s.open);
      const fileName = String(s.fileName ?? 'diem.txt');
      const lines = (Array.isArray(s.lines) ? s.lines : []) as string[];
      this.addMesh(new THREE.BoxGeometry(3.2, 2.2, 2.2), 0x475569, [0, 1.1, -0.5]);
      this.addMesh(new THREE.BoxGeometry(2.8, 0.9, 2.0), 0x94a3b8, [0, 0.9, open ? 0.8 : -0.3]);
      const lbl = makeTextSprite(`📄 ${fileName}\n${lines.join('\n') || '(tệp trống)'}`, {
        bg: '#fffef5',
        border: '#0d9488',
        fontSize: 22,
        width: 340,
        height: 120,
        scale: 1.0
      });
      lbl.position.set(0, 2.5, open ? 0.9 : 0.2);
      this.stageGroup.add(lbl);
      return;
    }

    // Default: library cabinet (dict/set/tuple)
    const cards = (Array.isArray(s.cards) ? s.cards : []) as Array<{ key: string; value: string }>;
    const activeKey = String(s.activeKey ?? '').toLowerCase();
    const spacing = 2.0;
    const startX = -((cards.length - 1) * spacing) / 2;
    cards.forEach((c, i) => {
      const x = startX + i * spacing;
      const hit = activeKey && c.key.toLowerCase() === activeKey;
      this.addMesh(new THREE.BoxGeometry(1.5, 1.1, 1.4), hit ? 0x10b981 : 0x78350f, [x, 0.6, hit ? 0.65 : 0], {
        emissive: hit ? 0x059669 : undefined
      });
      const sp = makeTextSprite(`"${c.key}"\n→ ${c.value}`, {
        bg: hit ? '#dcfce7' : '#fef3c7',
        border: hit ? '#16a34a' : '#b45309',
        fontSize: 22,
        width: 220,
        height: 86,
        scale: 0.78
      });
      sp.position.set(x, 1.75, hit ? 0.65 : 0);
      this.stageGroup.add(sp);
    });
  }

  private buildTurtlePaper(s: Record<string, unknown>): void {
    const segments = (Array.isArray(s.segments) ? s.segments : []) as Array<{ x1: number; y1: number; x2: number; y2: number; color: string }>;
    const tx = Number(s.x ?? 0);
    const ty = Number(s.y ?? 0);
    const angle = Number(s.angle ?? 0);

    // Cream drawing sheet on desk
    this.addMesh(new THREE.BoxGeometry(7.6, 0.08, 4.8), 0xfffef8, [0, 0.04, 0]);
    const scale = 0.024;
    const offsetX = -0.6;
    const offsetZ = 0.9;

    for (const seg of segments) {
      const p1 = new THREE.Vector3(offsetX + seg.x1 * scale, 0.12, offsetZ - seg.y1 * scale);
      const p2 = new THREE.Vector3(offsetX + seg.x2 * scale, 0.12, offsetZ - seg.y2 * scale);
      const dist = p1.distanceTo(p2);
      if (dist < 0.001) continue;
      const bar = this.addMesh(new THREE.BoxGeometry(dist, 0.06, 0.07), seg.color || '#2563eb', [
        (p1.x + p2.x) / 2,
        0.11,
        (p1.z + p2.z) / 2
      ]);
      bar.rotation.y = -Math.atan2(p2.z - p1.z, p2.x - p1.x);
    }

    // Cute 3D Turtle!
    const turtle = new THREE.Group();
    const shell = new THREE.Mesh(
      new THREE.SphereGeometry(0.32, 16, 12),
      new THREE.MeshStandardMaterial({ color: 0x15803d, roughness: 0.4 })
    );
    shell.scale.set(1.15, 0.6, 0.95);
    turtle.add(shell);

    const head = new THREE.Mesh(
      new THREE.SphereGeometry(0.14, 12, 12),
      new THREE.MeshStandardMaterial({ color: 0x4ade80 })
    );
    head.position.set(0.38, 0.04, 0);
    turtle.add(head);

    turtle.position.set(offsetX + tx * scale, 0.24, offsetZ - ty * scale);
    turtle.rotation.y = (angle * Math.PI) / 180;
    this.stageGroup.add(turtle);
  }

  resize(): void {
    if (this.disposed) return;
    const width = Math.max(this.container.clientWidth, 300);
    const height = Math.max(this.container.clientHeight, 240);
    this.camera.aspect = width / height;
    this.camera.updateProjectionMatrix();
    this.renderer.setSize(width, height);
  }

  dispose(): void {
    this.disposed = true;
    cancelAnimationFrame(this.animId);
    this.clearStage();
    this.controls.dispose();
    this.renderer.dispose();
    if (this.renderer.domElement.parentElement === this.container) {
      this.container.removeChild(this.renderer.domElement);
    }
  }
}

function clampIdx(i: number, len: number): number {
  return Math.max(0, Math.min(Math.max(0, len - 1), i));
}

