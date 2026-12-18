const mount = document.getElementById('gym-scene');

const reducedMotion = window.matchMedia(
  '(prefers-reduced-motion: reduce)'
).matches;

async function startScene() {
  if (!mount) return;

  let THREE;

  try {
    THREE = await import(
      'https://cdn.jsdelivr.net/npm/three@0.160.1/build/three.module.js'
    );
  } catch (error) {
    console.warn(
      '3D library unavailable; showing decorative fallback.',
      error
    );
    return;
  }

  let renderer;

  try {
    renderer = new THREE.WebGLRenderer({
      antialias: true,
      alpha: true,
      powerPreference: 'high-performance'
    });
  } catch (error) {
    console.warn(
      'WebGL unavailable; showing decorative fallback.',
      error
    );
    return;
  }

  renderer.setPixelRatio(
    Math.min(window.devicePixelRatio || 1, 1.75)
  );

  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.45;

  mount.appendChild(renderer.domElement);
  mount.querySelector('.scene-fallback')?.remove();

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(35, 1, 0.1, 100);

  camera.position.set(0, 1.5, 12.5);
  camera.lookAt(0, 0, 0);

  scene.add(new THREE.AmbientLight(0xe9cbb2, 1.4));

  const key = new THREE.PointLight(0xffc78b, 90, 25);

  key.position.set(-4, 5, 6);
  scene.add(key);

  const rim = new THREE.PointLight(0x9c6544, 75, 22);

  rim.position.set(5, -2, -3);
  scene.add(rim);

  const bronze = new THREE.MeshStandardMaterial({
    color: 0xa16a3c,
    metalness: 0.88,
    roughness: 0.23
  });

  const bronzeLight = new THREE.MeshStandardMaterial({
    color: 0xe6ae6e,
    metalness: 0.8,
    roughness: 0.23
  });

  const rubber = new THREE.MeshStandardMaterial({
    color: 0x17191b,
    metalness: 0.16,
    roughness: 0.73
  });

  const metal = new THREE.MeshStandardMaterial({
    color: 0x9fa4a9,
    metalness: 0.94,
    roughness: 0.2
  });

  const darkMetal = new THREE.MeshStandardMaterial({
    color: 0x353638,
    metalness: 0.75,
    roughness: 0.33
  });

  function cylinder(
    group,
    topRadius,
    bottomRadius,
    height,
    material,
    x = 0,
    y = 0,
    z = 0,
    radial = 40,
    axis = 'y'
  ) {
    const mesh = new THREE.Mesh(
      new THREE.CylinderGeometry(
        topRadius,
        bottomRadius,
        height,
        radial
      ),
      material
    );

    mesh.position.set(x, y, z);

    if (axis === 'x') mesh.rotation.z = Math.PI / 2;

    group.add(mesh);

    return mesh;
  }

  function torus(
    group,
    radius,
    tube,
    material,
    x = 0,
    y = 0,
    z = 0
  ) {
    const mesh = new THREE.Mesh(
      new THREE.TorusGeometry(radius, tube, 12, 60),
      material
    );

    mesh.position.set(x, y, z);
    group.add(mesh);

    return mesh;
  }

  function createDumbbell() {
    const group = new THREE.Group();

    cylinder(group, .105, .105, 2.25, metal, 0, 0, 0, 32, 'x');

    // Hexagonal rubber heads, distinct from generic icons.
    [-.82, .82].forEach(x => {
      cylinder(group, .43, .43, .47, rubber, x, 0, 0, 6, 'x');

      cylinder(
        group,
        .29,
        .29,
        .012,
        darkMetal,
        x + (x > 0 ? .243 : -.243),
        0,
        0,
        6,
        'x'
      );
    });

    [-1.12, 1.12].forEach(x =>
      cylinder(group, .18, .18, .08, metal, x, 0, 0, 32, 'x')
    );

    group.scale.setScalar(.72);

    return group;
  }

  function createBarbell() {
    const group = new THREE.Group();

    cylinder(group, .052, .052, 3.45, metal, 0, 0, 0, 24, 'x');

    [-1, 1].forEach(sign => {
      cylinder(
        group,
        .40,
        .40,
        .19,
        rubber,
        sign * 1.14,
        0,
        0,
        40,
        'x'
      );

      cylinder(
        group,
        .33,
        .33,
        .13,
        rubber,
        sign * 1.36,
        0,
        0,
        40,
        'x'
      );

      cylinder(
        group,
        .11,
        .11,
        .12,
        metal,
        sign * 1.49,
        0,
        0,
        24,
        'x'
      );
    });

    group.scale.setScalar(.68);

    return group;
  }

  function createPlate() {
    const group = new THREE.Group();

    cylinder(group, .72, .72, .18, rubber, 0, 0, 0, 64, 'z');

    // Cylinder default axis is Y; orient disc to face the camera.
    group.children[0].rotation.x = Math.PI / 2;

    torus(group, .59, .045, darkMetal, 0, 0, .1);
    torus(group, .21, .055, metal, 0, 0, .105);

    cylinder(
      group,
      .12,
      .12,
      .20,
      metal,
      0,
      0,
      0,
      40
    ).rotation.x = Math.PI / 2;

    group.scale.setScalar(.85);

    return group;
  }

  // Central bronze world with layered rings and a rotating meridian.
  const world = new THREE.Group();

  scene.add(world);

  const globe = new THREE.Mesh(
    new THREE.SphereGeometry(1.26, 64, 48),
    bronze
  );

  world.add(globe);

  const inner = new THREE.Mesh(
    new THREE.SphereGeometry(1.29, 48, 32),
    new THREE.MeshBasicMaterial({
      color: 0xd5a06b,
      wireframe: true,
      transparent: true,
      opacity: .085
    })
  );

  world.add(inner);

  const worldRing = new THREE.Mesh(
    new THREE.TorusGeometry(1.61, .013, 10, 120),
    bronzeLight
  );

  worldRing.rotation.x = 1.1;
  worldRing.rotation.y = .25;

  world.add(worldRing);

  const worldRing2 = new THREE.Mesh(
    new THREE.TorusGeometry(1.47, .008, 8, 120),
    bronzeLight
  );

  worldRing2.rotation.x = .45;
  worldRing2.rotation.y = -.35;

  world.add(worldRing2);

  const equipment = [
    createDumbbell(),
    createBarbell(),
    createPlate()
  ];

  equipment.forEach(item => scene.add(item));

  const orbitTrack = new THREE.Mesh(
    new THREE.TorusGeometry(3.18, .008, 8, 150),
    new THREE.MeshBasicMaterial({
      color: 0xd5a06b,
      transparent: true,
      opacity: .25
    })
  );

  orbitTrack.rotation.x = Math.PI / 2.6;

  scene.add(orbitTrack);

  let mouseX = 0,
    mouseY = 0;

  mount.addEventListener('pointermove', event => {
    if (event.pointerType === 'touch') return;

    const rect = mount.getBoundingClientRect();

    mouseX = ((event.clientX - rect.left) / rect.width - .5) * .32;
    mouseY = ((event.clientY - rect.top) / rect.height - .5) * .18;
  });

  mount.addEventListener('pointerleave', () => {
    mouseX = 0;
    mouseY = 0;
  });

  function resize() {
    const width = Math.max(1, mount.clientWidth);
    const height = Math.max(1, mount.clientHeight);

    camera.aspect = width / height;
    camera.position.z = width < 480 ? 17.5 : width < 750 ? 14.6 : 12.5;

    camera.updateProjectionMatrix();
    renderer.setSize(width, height, false);
  }

  resize();

  const observer = new ResizeObserver(resize);

  observer.observe(mount);

  const clock = new THREE.Clock();

  let animationId;

  function animate() {
    const t = reducedMotion ? 0 : clock.getElapsedTime();

    world.rotation.y = t * .16;
    world.rotation.z = Math.sin(t * .25) * .055;

    const radius = 3.2;

    equipment.forEach((item, i) => {
      const a = t * .34 + i * (Math.PI * 2 / 3) - Math.PI / 2;

      item.position.set(
        Math.cos(a) * radius,
        Math.sin(a) * radius * .43,
        Math.sin(a) * 1.55
      );

      const depthScale = .87 + (item.position.z + 1.55) / 3.1 * .25;

      item.scale.setScalar(depthScale);
      item.rotation.y = t * (i % 2 === 0 ? .7 : -.55) + i;
      item.rotation.z = Math.sin(t * .5 + i) * .2;
    });

    camera.position.x += (mouseX - camera.position.x) * .025;
    camera.position.y += (1.5 - mouseY - camera.position.y) * .025;

    camera.lookAt(0, 0, 0);
    renderer.render(scene, camera);

    if (!reducedMotion && !document.hidden)
      animationId = requestAnimationFrame(animate);
  }

  animate();

  document.addEventListener('visibilitychange', () => {
    if (document.hidden) cancelAnimationFrame(animationId);
    else if (!reducedMotion) {
      clock.getDelta();
      animate();
    }
  });
}

startScene();