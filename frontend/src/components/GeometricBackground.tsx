"use client";

import React, { useEffect, useRef } from "react";

export default function GeometricBackground() {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let animationFrameId: number;
    let width = (canvas.width = window.innerWidth);
    let height = (canvas.height = window.innerHeight);

    // Mouse tracking for 3D parallax tilt
    let mouseX = width / 2;
    let mouseY = height / 2;
    let targetMouseX = width / 2;
    let targetMouseY = height / 2;

    const handleMouseMove = (e: MouseEvent) => {
      targetMouseX = e.clientX;
      targetMouseY = e.clientY;
    };

    const handleResize = () => {
      if (!canvas) return;
      width = canvas.width = window.innerWidth;
      height = canvas.height = window.innerHeight;
    };

    window.addEventListener("mousemove", handleMouseMove);
    window.addEventListener("resize", handleResize);

    // 1. Concentric Neon Tunnel Squares
    // Each square has a z-depth from 0 (vanishing point) to 1000 (passes camera)
    const NUM_SQUARES = 18;
    const squares = Array.from({ length: NUM_SQUARES }, (_, i) => ({
      z: (i / NUM_SQUARES) * 1000,
      rot: (i % 2 === 0 ? 1 : -1) * 0.05 * (i / NUM_SQUARES),
    }));

    // 2. Floating 3D Star/Particle field
    const NUM_PARTICLES = 65;
    const particles = Array.from({ length: NUM_PARTICLES }, () => ({
      x: (Math.random() - 0.5) * width * 1.5,
      y: (Math.random() - 0.5) * height * 1.5,
      z: Math.random() * 1000,
      size: Math.random() * 2 + 1,
      color: Math.random() > 0.4 ? "#22d3ee" : Math.random() > 0.5 ? "#2dd4bf" : "#38bdf8",
      speed: Math.random() * 2 + 1.5,
    }));

    // 3. Cyber Scanning Wave
    let scanY = 0;

    let time = 0;

    const render = () => {
      time += 0.015;

      // Smooth mouse damping
      mouseX += (targetMouseX - mouseX) * 0.04;
      mouseY += (targetMouseY - mouseY) * 0.04;

      const vanishingX = width / 2 + (mouseX - width / 2) * 0.15;
      const vanishingY = height / 2 + (mouseY - height / 2) * 0.15;

      // Clear with dark subtle fade for motion trail
      ctx.fillStyle = "rgba(2, 11, 18, 0.45)";
      ctx.fillRect(0, 0, width, height);

      // --- DRAW 3D PARTICLES ---
      for (let i = 0; i < particles.length; i++) {
        const p = particles[i];
        p.z -= p.speed;
        if (p.z <= 10) {
          p.z = 1000;
          p.x = (Math.random() - 0.5) * width * 1.5;
          p.y = (Math.random() - 0.5) * height * 1.5;
        }

        const fov = 400;
        const scale = fov / (fov + p.z);
        const px = vanishingX + p.x * scale;
        const py = vanishingY + p.y * scale;

        if (px >= 0 && px <= width && py >= 0 && py <= height) {
          const alpha = Math.min(1, Math.max(0, (1 - p.z / 1000) * 1.2));
          ctx.beginPath();
          ctx.arc(px, py, p.size * scale * 2, 0, Math.PI * 2);
          ctx.fillStyle = p.color;
          ctx.globalAlpha = alpha;
          ctx.shadowBlur = 8;
          ctx.shadowColor = p.color;
          ctx.fill();
        }
      }

      // Draw subtle connecting lines between close particles
      ctx.globalAlpha = 0.15;
      ctx.strokeStyle = "#22d3ee";
      ctx.lineWidth = 0.7;
      for (let i = 0; i < particles.length; i += 3) {
        for (let j = i + 1; j < particles.length; j += 4) {
          const fov = 400;
          const p1 = particles[i];
          const p2 = particles[j];
          if (Math.abs(p1.z - p2.z) < 150) {
            const s1 = fov / (fov + p1.z);
            const s2 = fov / (fov + p2.z);
            const x1 = vanishingX + p1.x * s1;
            const y1 = vanishingY + p1.y * s1;
            const x2 = vanishingX + p2.x * s2;
            const y2 = vanishingY + p2.y * s2;
            const dist = Math.hypot(x1 - x2, y1 - y2);
            if (dist < 120) {
              ctx.beginPath();
              ctx.moveTo(x1, y1);
              ctx.lineTo(x2, y2);
              ctx.stroke();
            }
          }
        }
      }

      // --- DRAW 3D CONCENTRIC NEON TUNNEL SQUARES ---
      const tunnelSpeed = 2.4;
      const baseSize = Math.max(width, height) * 0.9;
      const fov = 350;

      // Sort back-to-front
      squares.sort((a, b) => b.z - a.z);

      for (let i = 0; i < squares.length; i++) {
        const sq = squares[i];
        sq.z -= tunnelSpeed;

        if (sq.z <= 0) {
          sq.z += 1000;
        }

        const scale = fov / (fov + sq.z);
        const size = baseSize * scale;

        // Progressive alpha and neon glow intensity as squares move closer
        const progress = 1 - sq.z / 1000; // 0 (far) to 1 (near)
        const alpha = Math.sin(progress * Math.PI) * 0.85;

        if (alpha <= 0.01) continue;

        const x = vanishingX - size / 2;
        const y = vanishingY - size / 2;

        ctx.save();
        ctx.translate(vanishingX, vanishingY);
        // Subtle rhythmic twist like the tesseract geometry
        const angle = Math.sin(time + sq.z * 0.002) * 0.04;
        ctx.rotate(angle);

        ctx.beginPath();
        const half = size / 2;
        ctx.rect(-half, -half, size, size);

        // Vibrant neon glow
        ctx.shadowBlur = 16 * progress;
        ctx.shadowColor = i % 3 === 0 ? "#00f2fe" : i % 3 === 1 ? "#2dd4bf" : "#38bdf8";
        ctx.strokeStyle = i % 3 === 0 ? "rgba(0, 242, 254, " + alpha + ")" : "rgba(45, 212, 191, " + alpha + ")";
        ctx.lineWidth = Math.max(1, 2.8 * scale * 2);
        ctx.stroke();

        // Draw 3D connecting depth lines from square corners back toward the vanishing point
        if (i % 2 === 0 && progress > 0.3) {
          ctx.strokeStyle = "rgba(34, 211, 238, " + (alpha * 0.35) + ")";
          ctx.lineWidth = 1;
          ctx.beginPath();
          // Corner diagonals connecting perspective
          const innerFactor = 0.7;
          ctx.moveTo(-half, -half);
          ctx.lineTo(-half * innerFactor, -half * innerFactor);
          ctx.moveTo(half, -half);
          ctx.lineTo(half * innerFactor, -half * innerFactor);
          ctx.moveTo(half, half);
          ctx.lineTo(half * innerFactor, half * innerFactor);
          ctx.moveTo(-half, half);
          ctx.lineTo(-half * innerFactor, half * innerFactor);
          ctx.stroke();
        }

        ctx.restore();
      }

      // --- CYBER SCAN BEAM ---
      scanY += 3;
      if (scanY > height + 200) scanY = -100;

      const scanGrad = ctx.createLinearGradient(0, scanY - 50, 0, scanY + 50);
      scanGrad.addColorStop(0, "rgba(34, 211, 238, 0)");
      scanGrad.addColorStop(0.5, "rgba(34, 211, 238, 0.12)");
      scanGrad.addColorStop(1, "rgba(34, 211, 238, 0)");

      ctx.fillStyle = scanGrad;
      ctx.fillRect(0, scanY - 50, width, 100);

      ctx.shadowBlur = 0;
      ctx.globalAlpha = 1.0;

      animationFrameId = requestAnimationFrame(render);
    };

    render();

    return () => {
      window.removeEventListener("mousemove", handleMouseMove);
      window.removeEventListener("resize", handleResize);
      cancelAnimationFrame(animationFrameId);
    };
  }, []);

  return (
    <canvas
      ref={canvasRef}
      className="fixed inset-0 w-full h-full pointer-events-none z-0"
      style={{ display: "block" }}
    />
  );
}
