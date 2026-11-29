"use client";

import React, { useState } from "react";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";
import Link from "next/link";
import {
  ShieldCheck,
  Building2,
  CheckCircle2,
  Lock,
  Globe2,
  FileCheck2,
  ArrowRight
} from "lucide-react";

export default function AboutPage() {
  return (
    <div className="min-h-screen flex flex-col bg-[#f8fafc] text-slate-900 font-sans">
      <Navbar />

      <main className="flex-1 py-12 md:py-16">
        <div className="max-w-4xl mx-auto px-4 sm:px-6">
          {/* Header */}
          <div className="text-center max-w-2xl mx-auto mb-12">
            <span className="text-xs font-bold uppercase tracking-wider text-teal-700">Civic Integrity & Safety</span>
            <h1 className="text-3xl sm:text-4xl font-extrabold text-[#0f2b48] mt-1">
              About SchemeKart AI
            </h1>
            <p className="mt-3 text-sm text-slate-600 leading-relaxed">
              Empowering Indian citizens with transparent, trustworthy, and verified access to public welfare schemes.
            </p>
          </div>

          {/* Mission Card */}
          <div className="bg-white rounded-2xl border border-slate-200 p-8 shadow-xs mb-8 space-y-4">
            <h2 className="text-xl font-bold text-[#0f2b48]">Our Mission</h2>
            <p className="text-sm text-slate-600 leading-relaxed">
              Every year, thousands of eligible citizens fail to receive government assistance because welfare schemes are buried across fragmented departmental portals, written in complex legal terms, or known only by administrative abbreviations.
            </p>
            <p className="text-sm text-slate-600 leading-relaxed">
              <strong>SchemeKart AI</strong> bridges this divide. Using autonomous multi-agent artificial intelligence, citizens can simply explain what they need in English or தமிழ் via text or voice, and receive step-by-step guidance to authentic government support.
            </p>
          </div>

          {/* Core Principles Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-12">
            <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-xs">
              <div className="w-10 h-10 rounded-xl bg-emerald-50 text-emerald-700 flex items-center justify-center mb-3">
                <ShieldCheck className="w-5 h-5" />
              </div>
              <h3 className="text-base font-bold text-[#0f2b48]">100% Verified Scheme Data</h3>
              <p className="text-xs text-slate-600 mt-2 leading-relaxed">
                Every scheme record links to official .gov.in and .tn.gov.in state portals. We never hallucinate or invent government benefits, loan terms, or deadlines.
              </p>
            </div>

            <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-xs">
              <div className="w-10 h-10 rounded-xl bg-rose-50 text-rose-700 flex items-center justify-center mb-3">
                <Lock className="w-5 h-5" />
              </div>
              <h3 className="text-base font-bold text-[#0f2b48]">Zero Credential Harvesting</h3>
              <p className="text-xs text-slate-600 mt-2 leading-relaxed">
                We never collect Aadhaar numbers, OTPs, or bank passwords. All final applications are safely submitted by citizens on authentic government websites.
              </p>
            </div>

            <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-xs">
              <div className="w-10 h-10 rounded-xl bg-teal-50 text-teal-700 flex items-center justify-center mb-3">
                <Globe2 className="w-5 h-5" />
              </div>
              <h3 className="text-base font-bold text-[#0f2b48]">Bilingual & Accessible</h3>
              <p className="text-xs text-slate-600 mt-2 leading-relaxed">
                Supporting both English and Tamil natively, with browser-native speech recognition to eliminate literacy barriers for rural citizens and students.
              </p>
            </div>

            <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-xs">
              <div className="w-10 h-10 rounded-xl bg-amber-50 text-amber-700 flex items-center justify-center mb-3">
                <Building2 className="w-5 h-5" />
              </div>
              <h3 className="text-base font-bold text-[#0f2b48]">Independent Civic Tech</h3>
              <p className="text-xs text-slate-600 mt-2 leading-relaxed">
                We operate as an independent discovery tool without claiming official government endorsement, ensuring impartiality and transparency for all users.
              </p>
            </div>
          </div>

          {/* Call to Action */}
          <div className="text-center pt-4">
            <Link
              href="/discover"
              className="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-[#0f2b48] hover:bg-[#0b1f35] text-white font-bold text-xs shadow-md transition-all"
            >
              <span>Explore Schemes with AI Assistant</span>
              <ArrowRight className="w-4 h-4" />
            </Link>
          </div>
        </div>
      </main>

      <Footer />
    </div>
  );
}
