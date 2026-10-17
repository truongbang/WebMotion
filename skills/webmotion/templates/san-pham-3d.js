/* Khối 3D dùng lại cho trang giới thiệu sản phẩm (Three.js 0.170, ES module).
   Chép file này vào thư mục trang, import: import * as P3 from "./san-pham-3d.js";
   Mọi hàm nhận `THREE` và `renderer` từ trang để không phải tải Three.js hai lần.

   Chọn khối theo dáng sản phẩm:
   - lathe(): vật tròn xoay (lon, chai, cốc, lọ, nến). Cần ảnh chính diện đã tách nền + file .json đo dáng
             (scripts/do-dang-tron-xoay.py). Nhãn chiếu thẳng lên mặt trụ, nhìn từ sau chữ vẫn xuôi.
   - puffy(): vật dẹt hoặc hữu cơ (bánh, đồ ăn, giày nhìn ngang, túi). Ảnh tách nền + bản đồ độ phồng
             (scripts/tao-do-sau.py). Xoay trọn vòng được, mặt sau là ảnh soi gương.
   - box():   hộp, sách, điện thoại, máy móc vuông vức. Mỗi mặt một ảnh (hoặc màu).
   - softShadow(): bóng mềm dưới sản phẩm.
   - dragSpin(): kéo chuột hoặc vuốt để xoay, có quán tính, tự quay về góc gốc.
   - toonMaterial(), outline(): tô bậc và viền đen cho style phẳng, vẽ tay, pop (dùng kèm setupRenderer tone "none").
   - followSlot(): vật 3D bám theo một ô trong DOM, để bố cục do CSS quyết định. */

/* tone: "aces" cho ảnh chụp, kim loại, điện ảnh; "none" cho style phẳng, toon, màu khối (04, 05, 08...)
   vì ACES làm ngả màu thương hiệu. */
export function setupRenderer(THREE, canvas, {exposure = 1.05, envStrength = .04, tone = "aces"} = {}, RoomEnvironment){
  const renderer = new THREE.WebGLRenderer({canvas, antialias:true, alpha:true, powerPreference:"high-performance"});
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.setClearColor(0x000000, 0);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = tone === "none" ? THREE.NoToneMapping : THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = exposure;
  const scene = new THREE.Scene();
  if (RoomEnvironment) scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), envStrength).texture;
  return {renderer, scene};
}

/* Vật tròn xoay. file: đường dẫn không đuôi, cần <file>.webp và <file>.json.
   height: chiều cao trong không gian 3D. material: tham số MeshStandardMaterial (nhôm: metalness .35 roughness .3;
   thủy tinh: dùng MeshPhysicalMaterial riêng; giấy, gốm: metalness 0 roughness .7). */
/* makeMaterial: hàm tự tạo vật liệu (ví dụ () => toonMaterial(THREE)) cho style phẳng; bỏ trống thì dùng MeshStandardMaterial.
   onBuilt(group): gọi khi đã dựng xong lưới (ảnh có thể về sau), dùng để gắn viền outline(), đo kích thước... */
export function lathe(THREE, renderer, manager, file, {height = 5, segs = innerWidth < 760 ? 48 : 96, material = {metalness:.35, roughness:.3, envMapIntensity:.9}, makeMaterial = null, onBuilt = null} = {}){
  const g = new THREE.Group();
  const mat = makeMaterial ? makeMaterial() : new THREE.MeshStandardMaterial(material);
  new THREE.TextureLoader(manager).load(`${file}.webp`, t => {
    t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = renderer.capabilities.getMaxAnisotropy(); mat.map = t; mat.needsUpdate = true;
  });
  const fl = new THREE.FileLoader(manager); fl.setResponseType("json");
  fl.load(`${file}.json`, d => {
    const W = height / d.aspect;   // bề rộng ảnh trong không gian 3D
    const pts = d.profile.map(([v, r]) => new THREE.Vector2(Math.max(r * W, .001), (v - .5) * height));
    pts.unshift(new THREE.Vector2(.001, pts[0].y)); pts.push(new THREE.Vector2(.001, pts[pts.length - 1].y));   // khép đáy, nắp
    // hai nửa: nửa trước chiếu xuôi, nửa sau chiếu lật để chữ vẫn đọc xuôi khi nhìn từ phía sau
    [[-Math.PI / 2, 1], [Math.PI / 2, -1]].forEach(([start, dir]) => {
      const geo = new THREE.LatheGeometry(pts, segs, start, Math.PI);
      const p = geo.attributes.position, uv = geo.attributes.uv;
      for (let i = 0; i < p.count; i++) uv.setXY(i, .5 + dir * p.getX(i) / W, p.getY(i) / height + .5);
      geo.computeVertexNormals();
      g.add(new THREE.Mesh(geo, mat));
    });
    g.userData.width = W; g.userData.height = height;   // bóng mềm đặt ở y = -height / 2
    onBuilt?.(g);
  });
  g.userData.mat = mat;
  return g;
}

/* Ánh sáng mẫu. preset: "studio" (trung tính), "am" (gỗ, đồ ăn), "lanh" (công nghệ, y tế),
   "hoang-hon" (viền cam phía sau), "toi" (điện ảnh, một chùm sáng gắt). Trả về các đèn để chỉnh tiếp. */
export function lights(THREE, scene, preset = "studio"){
  const P = {
    studio:     [[0xffffff, 0x2a2a2a, .9], [0xffffff, 2,   [-3, 4, 8]], [0xffffff, 2.2, [6, 2, -5]]],
    am:         [[0xfff1de, 0x3a1c0a, 1.2], [0xfff1de, 2.2, [-4, 5, 9]], [0xff9a3c, 3,   [7, 2, -7]]],
    lanh:       [[0xeef4ff, 0x1a2230, 1],  [0xf4f8ff, 2,   [-3, 4, 8]], [0x7fb2ff, 2.4, [6, 3, -5]]],
    "hoang-hon":[[0xffe9d2, 0x2a1408, .6], [0xfff0de, 1.6, [-3, 4, 8]], [0xff9a3c, 4.5, [6, 2, -5]]],
    toi:        [[0x8899aa, 0x050505, .25],[0xffffff, .6,  [-3, 4, 8]], [0xffffff, 5,   [5, 3, -4]]],
  }[preset] || [];
  const out = [];
  if (P[0]) { const h = new THREE.HemisphereLight(...P[0]); scene.add(h); out.push(h); }
  P.slice(1).forEach(([c, i, pos]) => { const d = new THREE.DirectionalLight(c, i); d.position.set(...pos); scene.add(d); out.push(d); });
  return out;
}

/* Vật liệu toon (tô bậc) cho style phẳng, vẽ tay, pop: steps = số bậc sáng tối. */
export function toonMaterial(THREE, {steps = 3, color = 0xffffff} = {}){
  const d = new Uint8Array(steps);
  for (let i = 0; i < steps; i++) d[i] = Math.round(80 + 175 * i / (steps - 1));
  const grad = new THREE.DataTexture(d, steps, 1, THREE.RedFormat);
  grad.minFilter = grad.magFilter = THREE.NearestFilter; grad.needsUpdate = true;
  return new THREE.MeshToonMaterial({color, gradientMap:grad});
}

/* Viền đen kiểu hoạt hình (inverted hull): nhân bản lưới, mặt sau, phình theo pháp tuyến.
   Gọi trong onBuilt của lathe() hoặc sau khi puffy() dựng xong. width: độ dày viền (đơn vị 3D). */
export function outline(THREE, group, {width = .05, color = 0x111111} = {}){
  const mat = new THREE.MeshBasicMaterial({color, side:THREE.BackSide});
  mat.onBeforeCompile = s => {
    s.uniforms.uW = {value:width};
    s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nuniform float uW;")
      .replace("#include <begin_vertex>", "vec3 transformed = position + normal * uW;");
  };
  [...group.children].filter(m => m.isMesh && !m.userData.isOutline).forEach(m => {
    const h = new THREE.Mesh(m.geometry, mat); h.userData.isOutline = true; h.renderOrder = m.renderOrder - 1;
    group.add(h);
  });
}

/* Cho vật 3D bám theo một ô (slot) trong DOM: bố cục do CSS quyết định, 3D tự theo khi đổi khổ màn hình.
   Trả về {x, y, scale} trong không gian 3D tại mặt phẳng z = 0, với camera phối cảnh nhìn thẳng trục z.
   unitH: chiều cao vật trong không gian 3D (để scale vật vừa chiều cao ô). */
export function followSlot(THREE, el, camera, unitH = 5){
  const r = el.getBoundingClientRect();
  const visH = 2 * Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2) * camera.position.z;   // chiều cao khung nhìn tại z = 0
  const px = visH / innerHeight;                                                              // 1 px CSS = bao nhiêu đơn vị 3D
  return {x:(r.left + r.width / 2 - innerWidth / 2) * px, y:-(r.top + r.height / 2 - innerHeight / 2) * px, scale:r.height * px / unitH};
}

/* Khối phồng từ ảnh phẳng. file: cần <dir>/<name>.webp và <dir>/_depth/<name>.png.
   width: bề rộng 3D; thick: độ phồng (0.15 lớp mỏng như rau, 0.5 tới 1 ổ bánh, giày). */
export function puffy(THREE, renderer, manager, dir, name, {width = 6, thick = .6, segs = innerWidth < 760 ? 110 : 190, renderOrder = 0, material = {roughness:.6, metalness:0}} = {}){
  const g = new THREE.Group();
  const mats = [THREE.FrontSide, THREE.BackSide].map(side => new THREE.MeshStandardMaterial({transparent:true, alphaTest:.45, side, ...material}));
  const loader = new THREE.TextureLoader(manager);
  let tex = null, dimg = null;
  const build = () => {
    if (!tex || !dimg) return;
    const sx = width, sy = sx * tex.image.height / tex.image.width;
    const c = document.createElement("canvas"); c.width = dimg.width; c.height = dimg.height;
    const ctx = c.getContext("2d", {willReadFrequently:true}); ctx.drawImage(dimg, 0, 0);
    const px = ctx.getImageData(0, 0, c.width, c.height).data;
    const at = (x, y) => px[(Math.min(c.height - 1, y) * c.width + Math.min(c.width - 1, x)) * 4] / 255;
    const depth = (u, v) => {   // nội suy song tuyến: sườn khối mịn, không lộ khe khi xoay nghiêng
      const fx = Math.max(0, u * (c.width - 1)), fy = Math.max(0, (1 - v) * (c.height - 1));
      const x = Math.floor(fx), y = Math.floor(fy), dx = fx - x, dy = fy - y;
      return (at(x, y) * (1 - dx) + at(x + 1, y) * dx) * (1 - dy) + (at(x, y + 1) * (1 - dx) + at(x + 1, y + 1) * dx) * dy;
    };
    const segY = Math.max(24, Math.round(segs * sy / sx));
    [1, -1].forEach((d, k) => {
      const geo = new THREE.PlaneGeometry(sx, sy, segs, segY);
      const pos = geo.attributes.position, uv = geo.attributes.uv;
      for (let i = 0; i < pos.count; i++) pos.setZ(i, d * depth(uv.getX(i), uv.getY(i)) * thick);
      geo.computeVertexNormals();
      const m = new THREE.Mesh(geo, mats[k]); m.renderOrder = renderOrder; g.add(m);
    });
    g.userData.height = sy;
  };
  loader.load(`${dir}/${name}.webp`, t => {
    t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = renderer.capabilities.getMaxAnisotropy();
    mats.forEach(m => { m.map = t; m.needsUpdate = true; }); tex = t; build();
  });
  loader.load(`${dir}/_depth/${name}.png`, t => { dimg = t.image; build(); });
  g.userData.mats = mats;
  g.userData.setOpacity = o => mats.forEach(m => { m.opacity = o; m.visible = o > .01; });
  return g;
}

/* Hộp: size [rộng, cao, sâu]; faces: 6 phần tử theo thứ tự +x, -x, +y, -y, +z (mặt trước), -z.
   Mỗi phần tử là đường dẫn ảnh hoặc mã màu "#rrggbb". Góc bo bằng bevel không cần: dùng roughness cao cho giấy. */
export function box(THREE, renderer, manager, size, faces, {material = {roughness:.55, metalness:0}} = {}){
  const loader = new THREE.TextureLoader(manager);
  const mats = faces.map(f => {
    const m = new THREE.MeshStandardMaterial({...material});
    if (typeof f === "string" && f.startsWith("#")) m.color.set(f);
    else loader.load(f, t => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = renderer.capabilities.getMaxAnisotropy(); m.map = t; m.needsUpdate = true; });
    return m;
  });
  return new THREE.Mesh(new THREE.BoxGeometry(...size), mats);
}

/* Bóng mềm: tấm phẳng nằm dưới sản phẩm. w, d: kích thước; strength: độ đậm 0..1. */
export function softShadow(THREE, w = 3.4, d = 3.4, strength = .6){
  const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d");
  const r = x.createRadialGradient(128, 128, 0, 128, 128, 128);
  r.addColorStop(0, `rgba(0,0,0,${strength})`); r.addColorStop(1, "rgba(0,0,0,0)");
  x.fillStyle = r; x.fillRect(0, 0, 256, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshBasicMaterial({map:t, transparent:true, depthWrite:false}));
  m.rotation.x = -Math.PI / 2;
  return m;
}

/* Kéo để xoay. Gắn vào các phần tử khu vực (section) cho phép kéo. Đọc .yaw mỗi khung hình và cộng vào rotation.y.
   Gọi .step() mỗi khung hình: quán tính giảm dần, khi gần dừng thì quay về bội số 360 độ gần nhất
   (để góc kéo không làm lệch phần câu chuyện cuộn phía sau). */
export function dragSpin(areas, {speed = .012, friction = .95, home = .03} = {}){
  const s = {on:false, x:0, yaw:0, vel:0};
  areas.forEach(el => {
    el.style.touchAction = "pan-y";
    el.addEventListener("pointerdown", e => {
      if (e.target.closest("a,button,input,select,textarea")) return;
      s.on = true; s.x = e.clientX; s.vel = 0; document.documentElement.classList.add("dragging");
    });
  });
  addEventListener("pointermove", e => { if (!s.on) return; const dx = e.clientX - s.x; s.x = e.clientX; s.vel = dx * speed; s.yaw += s.vel; });
  addEventListener("pointerup", () => { s.on = false; document.documentElement.classList.remove("dragging"); });
  s.step = () => {
    if (s.on) return;
    s.yaw += s.vel; s.vel *= friction;
    if (Math.abs(s.vel) < .004){ const h = Math.round(s.yaw / (Math.PI * 2)) * Math.PI * 2; s.yaw += (h - s.yaw) * home; }
  };
  return s;
}

/* Nhãn HTML bám theo một điểm trong không gian 3D (matrixWorld đã gồm scale, không nhân thêm). */
export function toScreen(THREE, obj, local, camera){
  const v = new THREE.Vector3(...local).applyMatrix4(obj.matrixWorld).project(camera);
  return {x:(v.x * .5 + .5) * innerWidth, y:(-v.y * .5 + .5) * innerHeight, behind:v.z > 1};
}
