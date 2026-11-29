"use client";

import React, { useState } from "react";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";
import Link from "next/link";
import {
  Sparkles,
  ArrowRight,
  ShieldCheck,
  CheckCircle2,
  Cpu,
  Database,
  FileCheck2,
  BookOpen,
  Send,
  Layers
} from "lucide-react";

export default function HowItWorksPage() {

  const agents = [
    {
      num: "01",
      name: "Need Understanding Agent",
      role: "Conversational Intent & Attribute Extraction",
      description:
        "Analyzes natural language queries in English and தமிழ் from voice or text. It extracts user purpose (higher education, crop loss, MSME credit, hospitalization), identifies key demographic attributes (gender, residence, income), and determines if critical details are missing to request targeted follow-ups.",
      icon: Cpu,
    },
    {
      num: "02",
      name: "Scheme Discovery Agent",
      role: "Zero-Hallucination Verified Search",
      description:
        "Queries authenticated Central and Tamil Nadu government scheme records. It calculates deterministic relevance scores based on sector tags, demographic conditions, and policy keywords. It never invents schemes, fabricated benefits, or fake URLs.",
      icon: Database,
    },
    {
      num: "03",
      name: "Eligibility Agent",
      role: "Deterministic Rule Verification",
      description:
        "Audits extracted citizen parameters against official scheme eligibility conditions (school background, land ownership, income thresholds). It outputs one of four audited statuses: Eligible, Potentially Eligible, Not Eligible, or Insufficient Information with condition audits.",
      icon: FileCheck2,
    },
    {
      num: "04",
      name: "Scheme Explanation Agent",
      role: "Plain-Language Translation & Entitlement Breakdown",
      description:
        "Translates formal government orders into transparent, accessible citizen language. It clarifies monthly stipend sums, capital subsidy percentages, loan interest rates, and required documentation checklists.",
      icon: BookOpen,
    },
    {
      num: "05",
      name: "Application Guidance Agent",
      role: "Safe Step-by-Step Portal Walkthrough",
      description:
        "Provides official application procedures (e.g. Uzhavan App, College Nodal Officers, DIC, National Scholarship Portal). It includes safety disclaimers alerting citizens never to share passwords or Aadhaar OTPs on unverified sites.",
      icon: Send,
    },
  ];

  return (
    <div className="min-h-screen flex flex-col bg-[#f8fafc] text-slate-900 font-sans">
      <Navbar />

      <main className="flex-1 py-12 md:py-16">
        <div className="max-w-5xl mx-auto px-4 sm:px-6">
          {/* Header */}
          <div className="text-center max-w-3xl mx-auto mb-14">
            <span className="text-xs font-bold uppercase tracking-wider text-teal-700">Architecture & Workflow</span>
            <h1 className="text-3xl sm:text-4xl font-extrabold text-[#0f2b48] mt-1">
              How SchemeKart AI Works
            </h1>
            <p className="mt-3 text-sm text-slate-600 leading-relaxed">
              SchemeKart AI replaces manual bureaucratic searching with a deterministic 5-agent AI workflow. Learn how your request is analyzed and verified against authentic Central and State government schemes.
            </p>
          </div>

          {/* Flow Diagram Banner */}
          <div className="bg-white rounded-2xl p-6 border border-slate-200 shadow-xs mb-12">
            <h3 className="text-xs font-bold uppercase tracking-wider text-slate-500 mb-4 text-center">
              The 5-Stage Multi-Agent Lifecycle
            </h3>
            <div className="grid grid-cols-1 sm:grid-cols-5 gap-3 text-center text-xs">
              <div className="p-3 bg-slate-50 rounded-xl border border-slate-200">
                <span className="w-6 h-6 rounded-full bg-[#0f2b48] text-white inline-flex items-center justify-center font-bold mb-2 text-[10px]">1</span>
                <p className="font-bold text-slate-800">Need Understanding</p>
                <p className="text-[10px] text-slate-500 mt-1">Extracts Category & Demographics</p>
              </div>
              <div className="p-3 bg-slate-50 rounded-xl border border-slate-200">
                <span className="w-6 h-6 rounded-full bg-teal-600 text-white inline-flex items-center justify-center font-bold mb-2 text-[10px]">2</span>
                <p className="font-bold text-slate-800">Scheme Discovery</p>
                <p className="text-[10px] text-slate-500 mt-1">Matches Verified Records</p>
              </div>
              <div className="p-3 bg-slate-50 rounded-xl border border-slate-200">
                <span className="w-6 h-6 rounded-full bg-teal-600 text-white inline-flex items-center justify-center font-bold mb-2 text-[10px]">3</span>
                <p className="font-bold text-slate-800">Eligibility Audit</p>
                <p className="text-[10px] text-slate-500 mt-1">Evaluates Mandatory Rules</p>
              </div>
              <div className="p-3 bg-slate-50 rounded-xl border border-slate-200">
                <span className="w-6 h-6 rounded-full bg-teal-600 text-white inline-flex items-center justify-center font-bold mb-2 text-[10px]">4</span>
                <p className="font-bold text-slate-800">Scheme Explanation</p>
                <p className="text-[10px] text-slate-500 mt-1">Benefits & Documents</p>
              </div>
              <div className="p-3 bg-slate-50 rounded-xl border border-slate-200">
                <span className="w-6 h-6 rounded-full bg-emerald-600 text-white inline-flex items-center justify-center font-bold mb-2 text-[10px]">5</span>
                <p className="font-bold text-slate-800">Guidance & Links</p>
                <p className="text-[10px] text-slate-500 mt-1">Official Portal Directions</p>
              </div>
            </div>
          </div>

          {/* Deep-Dive Agent Cards */}
          <div className="space-y-6 mb-14">
            {agents.map((agent) => {
              const Icon = agent.icon;
              return (
                <div
                  key={agent.num}
                  className="bg-white rounded-2xl border border-slate-200 p-6 shadow-xs hover:border-slate-300 transition-all flex flex-col md:flex-row gap-5 items-start"
                >
                  <div className="w-12 h-12 rounded-xl bg-teal-50 text-teal-700 flex items-center justify-center shrink-0">
                    <Icon className="w-6 h-6" />
                  </div>
                  <div className="flex-1">
                    <div className="flex items-center gap-2">
                      <span className="text-xs font-bold text-teal-700 uppercase tracking-wider">Agent {agent.num}</span>
                      <span className="text-slate-300">•</span>
                      <span className="text-xs text-slate-500 font-semibold">{agent.role}</span>
                    </div>
                    <h3 className="text-lg font-bold text-[#0f2b48] mt-1">{agent.name}</h3>
                    <p className="text-xs sm:text-sm text-slate-600 mt-2 leading-relaxed">
                      {agent.description}
                    </p>
                  </div>
                </div>
              );
            })}
          </div>

          {/* CTA Box */}
          <div className="bg-gradient-to-r from-[#0f2b48] to-teal-900 rounded-3xl p-8 text-center text-white">
            <h3 className="text-xl sm:text-2xl font-bold">Experience the Multi-Agent Workflow</h3>
            <p className="text-xs sm:text-sm text-teal-100 max-w-xl mx-auto mt-2">
              Speak or type your requirement in plain words and watch all five agents collaborate to deliver verified scheme guidance.
            </p>
            <Link
              href="/discover"
              className="mt-6 inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-teal-500 hover:bg-teal-400 text-slate-950 font-bold text-xs shadow-md transition-all"
            >
              <span>Launch AI Scheme Finder</span>
              <ArrowRight className="w-4 h-4" />
            </Link>
          </div>
        </div>
      </main>

      <Footer />
    </div>
  );
}
