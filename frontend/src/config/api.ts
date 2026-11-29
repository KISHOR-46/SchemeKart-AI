/**
 * SchemeKart AI - Frontend API Configuration
 * Supports production cloud deployments (Render, Railway, Fly.io) via NEXT_PUBLIC_API_BASE
 * Falls back to local FastAPI development server at http://127.0.0.1:8000
 */
export const API_BASE = (process.env.NEXT_PUBLIC_API_BASE || "http://127.0.0.1:8000").replace(/\/+$/, "");
