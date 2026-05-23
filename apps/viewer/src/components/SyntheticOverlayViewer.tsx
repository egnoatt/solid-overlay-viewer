"use client";

import { OrbitControls } from "@react-three/drei";
import { Canvas } from "@react-three/fiber";
import { useMemo, useState } from "react";
import * as THREE from "three";

type BoxSpec = {
  center: THREE.Vector3;
  size: THREE.Vector3;
};

const SYNTHETIC_BOXES: BoxSpec[] = [
  {
    center: new THREE.Vector3(0, 0, 0),
    size: new THREE.Vector3(2.6, 1.2, 0.8)
  },
  {
    center: new THREE.Vector3(0.55, 0.15, 0.7),
    size: new THREE.Vector3(0.9, 0.7, 0.6)
  },
  {
    center: new THREE.Vector3(-0.85, -0.35, 0.45),
    size: new THREE.Vector3(0.45, 0.45, 0.7)
  }
];

function seededRandom(seed: number) {
  let value = seed >>> 0;
  return () => {
    value += 0x6d2b79f5;
    let next = value;
    next = Math.imul(next ^ (next >>> 15), next | 1);
    next ^= next + Math.imul(next ^ (next >>> 7), next | 61);
    return ((next ^ (next >>> 14)) >>> 0) / 4294967296;
  };
}

function sampleBoxSurface(box: BoxSpec, random: () => number) {
  const face = Math.floor(random() * 6);
  const local = new THREE.Vector3(
    (random() - 0.5) * box.size.x,
    (random() - 0.5) * box.size.y,
    (random() - 0.5) * box.size.z
  );

  if (face === 0) local.x = box.size.x / 2;
  if (face === 1) local.x = -box.size.x / 2;
  if (face === 2) local.y = box.size.y / 2;
  if (face === 3) local.y = -box.size.y / 2;
  if (face === 4) local.z = box.size.z / 2;
  if (face === 5) local.z = -box.size.z / 2;

  return local.add(box.center);
}

function createSyntheticPointCloud() {
  const random = seededRandom(20260523);
  const transform = new THREE.Matrix4().compose(
    new THREE.Vector3(0.35, -0.18, 0.24),
    new THREE.Quaternion().setFromEuler(new THREE.Euler(0.12, -0.08, 0.22)),
    new THREE.Vector3(1, 1, 1)
  );
  const points: number[] = [];
  const sampleCount = 1800;

  for (let index = 0; index < sampleCount; index += 1) {
    const box = SYNTHETIC_BOXES[index % SYNTHETIC_BOXES.length];
    const point = sampleBoxSurface(box, random).applyMatrix4(transform);
    point.x += (random() - 0.5) * 0.035;
    point.y += (random() - 0.5) * 0.035;
    point.z += (random() - 0.5) * 0.035;
    points.push(point.x, point.y, point.z);
  }

  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute("position", new THREE.Float32BufferAttribute(points, 3));
  geometry.computeBoundingSphere();
  return geometry;
}

function SyntheticMesh({ visible }: { visible: boolean }) {
  return (
    <group visible={visible}>
      <mesh position={[0, 0, 0]}>
        <boxGeometry args={[2.6, 1.2, 0.8]} />
        <meshStandardMaterial color="#7dd3fc" roughness={0.72} metalness={0.05} transparent opacity={0.72} />
      </mesh>
      <mesh position={[0.55, 0.15, 0.7]}>
        <boxGeometry args={[0.9, 0.7, 0.6]} />
        <meshStandardMaterial color="#67e8f9" roughness={0.72} metalness={0.05} transparent opacity={0.72} />
      </mesh>
      <mesh position={[-0.85, -0.35, 0.45]}>
        <boxGeometry args={[0.45, 0.45, 0.7]} />
        <meshStandardMaterial color="#bae6fd" roughness={0.72} metalness={0.05} transparent opacity={0.72} />
      </mesh>
    </group>
  );
}

function SyntheticPointCloud({ visible }: { visible: boolean }) {
  const geometry = useMemo(() => createSyntheticPointCloud(), []);

  return (
    <points geometry={geometry} visible={visible}>
      <pointsMaterial color="#facc15" size={0.035} sizeAttenuation />
    </points>
  );
}

export default function SyntheticOverlayViewer() {
  const [showMesh, setShowMesh] = useState(true);
  const [showPointCloud, setShowPointCloud] = useState(true);

  return (
    <section className="viewer-layout" aria-label="Synthetic overlay viewer">
      <div className="viewer-stage">
        <Canvas
          className="viewer-canvas"
          camera={{ position: [4.8, 3.4, 4.2], fov: 45 }}
          dpr={[1, 2]}
          gl={{ antialias: true }}
        >
          <color attach="background" args={["#111827"]} />
          <ambientLight intensity={0.65} />
          <directionalLight position={[4, 5, 6]} intensity={1.6} />
          <directionalLight position={[-3, -2, 4]} intensity={0.45} />
          <gridHelper args={[6, 12, "#334155", "#263244"]} position={[0, 0, -0.42]} />
          <SyntheticMesh visible={showMesh} />
          <SyntheticPointCloud visible={showPointCloud} />
          <OrbitControls makeDefault enableDamping dampingFactor={0.08} />
        </Canvas>
      </div>

      <aside className="control-panel" aria-label="Viewer controls">
        <section className="panel-section">
          <h2>Layers</h2>
          <label className="toggle-row">
            <span>
              <span className="swatch mesh" aria-hidden="true" />
              Mesh
            </span>
            <input
              type="checkbox"
              checked={showMesh}
              onChange={(event) => setShowMesh(event.target.checked)}
              aria-label="Show mesh"
            />
          </label>
          <label className="toggle-row">
            <span>
              <span className="swatch cloud" aria-hidden="true" />
              Point cloud
            </span>
            <input
              type="checkbox"
              checked={showPointCloud}
              onChange={(event) => setShowPointCloud(event.target.checked)}
              aria-label="Show point cloud"
            />
          </label>
        </section>

        <section className="panel-section">
          <h2>Dataset</h2>
          <ul className="metric-list">
            <li>
              <strong>Source:</strong> generated in code
            </li>
            <li>
              <strong>Points:</strong> 1800
            </li>
            <li>
              <strong>Backend:</strong> not connected
            </li>
          </ul>
        </section>
      </aside>
    </section>
  );
}
