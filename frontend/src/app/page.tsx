"use client";

import React, { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";
import Link from "next/link";
import {
  Sparkles,
  ArrowRight,
  ShieldCheck,
  Landmark,
  Compass,
  CheckCircle2,
  Cpu,
  FileCheck2,
  ExternalLink,
  MessageSquareText,
  BadgeCheck,
  Building2,
  Layers,
  ArrowUpRight
} from "lucide-react";
import { useLanguage } from "@/context/LanguageContext";
import { VERIFIED_SCHEMES_FALLBACK, getSchemeName, getSchemeDescription, getSchemeBenefits } from "@/data/schemes";

export default function HomePage() {
  const router = useRouter();
  const { lang, t } = useLanguage();
  const [isAuthenticated, setIsAuthenticated] = useState<boolean | null>(null);

  useEffect(() => {
    try {
      const token = localStorage.getItem("schemekart_auth_token");
      if (!token) {
        router.replace("/login");
      } else {
        setIsAuthenticated(true);
      }
    } catch {
      router.replace("/login");
    }
  }, [router]);

  // Flagship schemes for teaser
  const featuredSchemes = [
    VERIFIED_SCHEMES_FALLBACK[0], // PM-KISAN
    VERIFIED_SCHEMES_FALLBACK[1], // MUDRA
    VERIFIED_SCHEMES_FALLBACK[6], // Pudhumai Penn
  ];

  if (isAuthenticated === null) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#f8fafc]">
        <div className="flex flex-col items-center gap-3">
          <div className="w-10 h-10 border-4 border-teal-600 border-t-transparent rounded-full animate-spin" />
          <p className="text-xs font-semibold text-slate-500">Checking citizen login session...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen flex flex-col bg-[#f8fafc] text-slate-900 font-sans w-full overflow-x-hidden">
      <Navbar />

      <main className="flex-1 w-full">
        {/* Hero & Platform Definition Section */}
        <section className="relative pt-12 pb-16 md:pt-20 md:pb-20 overflow-hidden w-full">
          {/* Subtle civic tricolor-tinted gradient background */}
          <div className="absolute top-0 inset-x-0 h-[480px] bg-gradient-to-b from-teal-50/70 via-slate-50 to-transparent pointer-events-none -z-10 w-full" />

          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center w-full">
            {/* National / State Official Platform Badge */}
            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-white border border-teal-200 text-teal-800 text-xs font-semibold mb-6 shadow-xs">
              <Sparkles className="w-3.5 h-3.5 text-teal-600" />
              <span>{t("hero_def_badge")}</span>
            </div>

            {/* Main Heading */}
            <h1 className="text-3xl sm:text-4xl md:text-5xl lg:text-6xl font-extrabold text-[#0f2b48] tracking-tight leading-tight md:leading-tight">
              {t("hero_title_1")}{" "}
              <br className="hidden sm:inline" />
              <span className="text-teal-700 underline decoration-teal-300 underline-offset-8">
                {t("hero_title_2")}
              </span>
            </h1>

            {/* Clear Platform Definition */}
            <p className="mt-6 text-base sm:text-lg text-slate-600 max-w-3xl mx-auto leading-relaxed">
              {t("hero_def_subtitle")}
            </p>

            {/* "LET'S START" NAVIGATION BOX (Primary Interaction Hub) */}
            <div className="mt-10 max-w-3xl mx-auto">
              <div className="relative bg-white rounded-3xl p-6 sm:p-8 border border-slate-200/90 shadow-xl shadow-slate-200/60 transition-all hover:shadow-2xl hover:shadow-teal-900/5">
                {/* Decorative subtle header badge */}
                <div className="flex items-center justify-between border-b border-slate-100 pb-4 mb-6">
                  <div className="flex items-center gap-2">
                    <span className="flex h-2.5 w-2.5 relative">
                      <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-teal-400 opacity-75"></span>
                      <span className="relative inline-flex rounded-full h-2.5 w-2.5 bg-teal-600"></span>
                    </span>
                    <span className="text-xs font-bold uppercase tracking-wider text-teal-700">
                      {lang === "ta" ? "நேரலை AI வழிகாட்டுதல்" : lang === "hi" ? "लाइव एआई सहायता" : "Interactive Citizen Gateway"}
                    </span>
                  </div>
                  <span className="text-[11px] font-semibold text-slate-500 bg-slate-100 px-2.5 py-1 rounded-md">
                    {lang === "ta" ? "32+ சரிபார்க்கப்பட்ட திட்டங்கள்" : lang === "hi" ? "32+ सत्यापित योजनाएं" : "32+ Verified Programs"}
                  </span>
                </div>

                <div className="text-center sm:text-left sm:flex sm:items-center sm:justify-between gap-6">
                  <div className="flex-1">
                    <h2 className="text-xl sm:text-2xl font-bold text-[#0f2b48] tracking-tight">
                      {t("lets_start_card_title")}
                    </h2>
                    <p className="text-xs sm:text-sm text-slate-600 mt-2 leading-relaxed">
                      {t("lets_start_card_subtitle")}
                    </p>
                  </div>
                </div>

                {/* Primary Action Buttons */}
                <div className="mt-6 pt-5 border-t border-slate-100 flex flex-col sm:flex-row items-stretch sm:items-center justify-center gap-3">
                  <Link
                    href="/discover"
                    className="inline-flex items-center justify-center gap-2.5 px-8 py-3.5 rounded-xl bg-[#0f2b48] hover:bg-[#0b1f35] text-white font-bold text-sm sm:text-base shadow-md transition-all hover:shadow-lg hover:-translate-y-0.5 group cursor-pointer"
                  >
                    <Compass className="w-4 h-4 text-teal-300" />
                    <span>{t("btn_lets_start")}</span>
                    <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
                  </Link>

                  <Link
                    href="/schemes"
                    className="inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-xl bg-slate-50 hover:bg-slate-100 text-slate-800 font-semibold text-xs sm:text-sm border border-slate-200 transition-colors cursor-pointer"
                  >
                    <Landmark className="w-4 h-4 text-orange-600" />
                    <span>{t("btn_browse_schemes_alt")}</span>
                  </Link>
                </div>

                {/* Quick Trust Highlights */}
                <div className="mt-6 pt-4 border-t border-slate-100 grid grid-cols-1 sm:grid-cols-3 gap-3 text-center sm:text-left">
                  <div className="flex items-center justify-center sm:justify-start gap-2 text-[11px] text-slate-600">
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600 shrink-0" />
                    <span>{t("lets_start_feature_1")}</span>
                  </div>
                  <div className="flex items-center justify-center sm:justify-start gap-2 text-[11px] text-slate-600">
                    <Cpu className="w-3.5 h-3.5 text-teal-600 shrink-0" />
                    <span>{t("lets_start_feature_2")}</span>
                  </div>
                  <div className="flex items-center justify-center sm:justify-start gap-2 text-[11px] text-slate-600">
                    <ExternalLink className="w-3.5 h-3.5 text-blue-600 shrink-0" />
                    <span>{t("lets_start_feature_3")}</span>
                  </div>
                </div>
              </div>

              {/* Verified Authority Guarantee Badge */}
              <div className="mt-5 flex items-center justify-center gap-2 text-xs text-slate-500">
                <ShieldCheck className="w-4 h-4 text-emerald-600 shrink-0" />
                <span>{t("trust_guarantee")}</span>
              </div>
            </div>
          </div>
        </section>

        {/* WORKING FLOW SECTION (Structured 4-Stage Process) */}
        <section className="py-16 md:py-24 bg-white border-y border-slate-200 w-full">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 w-full">
            <div className="text-center max-w-2xl mx-auto mb-16">
              <span className="text-xs font-bold uppercase tracking-wider text-teal-700 bg-teal-50 px-3 py-1 rounded-full border border-teal-200">
                {t("workflow_badge")}
              </span>
              <h2 className="text-2xl sm:text-3xl md:text-4xl font-extrabold text-[#0f2b48] mt-3">
                {t("workflow_title")}
              </h2>
              <p className="text-xs sm:text-sm text-slate-600 mt-2.5 leading-relaxed">
                {t("workflow_subtitle")}
              </p>
            </div>

            {/* 4-Step Interactive Flow Cards */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 relative">
              {/* Step 1 */}
              <div className="relative bg-slate-50/80 rounded-2xl p-6 border border-slate-200 hover:border-teal-400 hover:bg-white hover:shadow-lg transition-all group">
                <div className="flex items-center justify-between mb-5">
                  <div className="w-12 h-12 rounded-xl bg-teal-100 text-teal-800 flex items-center justify-center font-extrabold text-sm group-hover:scale-105 transition-transform">
                    <MessageSquareText className="w-6 h-6 text-teal-700" />
                  </div>
                  <span className="text-2xl font-black text-slate-300 group-hover:text-teal-400 transition-colors">
                    {t("wf_step1_num")}
                  </span>
                </div>
                <h3 className="text-base font-bold text-[#0f2b48]">
                  {t("wf_step1_title")}
                </h3>
                <p className="text-xs text-slate-600 mt-2.5 leading-relaxed">
                  {t("wf_step1_desc")}
                </p>
              </div>

              {/* Step 2 */}
              <div className="relative bg-slate-50/80 rounded-2xl p-6 border border-slate-200 hover:border-teal-400 hover:bg-white hover:shadow-lg transition-all group">
                <div className="flex items-center justify-between mb-5">
                  <div className="w-12 h-12 rounded-xl bg-indigo-100 text-indigo-800 flex items-center justify-center font-extrabold text-sm group-hover:scale-105 transition-transform">
                    <Cpu className="w-6 h-6 text-indigo-700" />
                  </div>
                  <span className="text-2xl font-black text-slate-300 group-hover:text-indigo-400 transition-colors">
                    {t("wf_step2_num")}
                  </span>
                </div>
                <h3 className="text-base font-bold text-[#0f2b48]">
                  {t("wf_step2_title")}
                </h3>
                <p className="text-xs text-slate-600 mt-2.5 leading-relaxed">
                  {t("wf_step2_desc")}
                </p>
              </div>

              {/* Step 3 */}
              <div className="relative bg-slate-50/80 rounded-2xl p-6 border border-slate-200 hover:border-teal-400 hover:bg-white hover:shadow-lg transition-all group">
                <div className="flex items-center justify-between mb-5">
                  <div className="w-12 h-12 rounded-xl bg-emerald-100 text-emerald-800 flex items-center justify-center font-extrabold text-sm group-hover:scale-105 transition-transform">
                    <FileCheck2 className="w-6 h-6 text-emerald-700" />
                  </div>
                  <span className="text-2xl font-black text-slate-300 group-hover:text-emerald-400 transition-colors">
                    {t("wf_step3_num")}
                  </span>
                </div>
                <h3 className="text-base font-bold text-[#0f2b48]">
                  {t("wf_step3_title")}
                </h3>
                <p className="text-xs text-slate-600 mt-2.5 leading-relaxed">
                  {t("wf_step3_desc")}
                </p>
              </div>

              {/* Step 4 */}
              <div className="relative bg-slate-50/80 rounded-2xl p-6 border border-slate-200 hover:border-teal-400 hover:bg-white hover:shadow-lg transition-all group">
                <div className="flex items-center justify-between mb-5">
                  <div className="w-12 h-12 rounded-xl bg-orange-100 text-orange-800 flex items-center justify-center font-extrabold text-sm group-hover:scale-105 transition-transform">
                    <Building2 className="w-6 h-6 text-orange-700" />
                  </div>
                  <span className="text-2xl font-black text-slate-300 group-hover:text-orange-400 transition-colors">
                    {t("wf_step4_num")}
                  </span>
                </div>
                <h3 className="text-base font-bold text-[#0f2b48]">
                  {t("wf_step4_title")}
                </h3>
                <p className="text-xs text-slate-600 mt-2.5 leading-relaxed">
                  {t("wf_step4_desc")}
                </p>
              </div>
            </div>

            {/* Bottom Callout to Launch Flow */}
            <div className="mt-12 text-center">
              <Link
                href="/how-it-works"
                className="inline-flex items-center gap-2 text-xs font-bold text-teal-800 hover:text-teal-950 bg-teal-50 hover:bg-teal-100 px-4 py-2 rounded-lg border border-teal-200 transition-all cursor-pointer"
              >
                <span>
                  {lang === "ta"
                    ? "5-ஏஜென்ட் AI கட்டமைப்பை பற்றி மேலும் அறிக"
                    : lang === "hi"
                    ? "5-एजेंट एआई आर्किटेक्चर के बारे में अधिक जानें"
                    : "Deep-Dive into our 5-Agent Architecture"}
                </span>
                <ArrowRight className="w-3.5 h-3.5" />
              </Link>
            </div>
          </div>
        </section>

        {/* Featured Schemes Teaser */}
        <section className="py-16 bg-slate-50 w-full">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 w-full">
            <div className="flex flex-col sm:flex-row sm:items-end justify-between mb-8 gap-4">
              <div>
                <span className="text-xs font-bold uppercase tracking-wider text-teal-700">
                  {lang === "ta" ? "முதன்மையான திட்டங்கள்" : lang === "hi" ? "प्रमुख जनकल्याण योजनाएं" : "Flagship Welfare Programs"}
                </span>
                <h2 className="text-2xl font-bold text-[#0f2b48] mt-1">{t("section_featured_title")}</h2>
              </div>
              <Link
                href="/schemes"
                className="text-xs font-bold text-teal-700 hover:text-teal-900 inline-flex items-center gap-1 cursor-pointer"
              >
                <span>{t("btn_view_all_schemes")}</span>
                <ArrowRight className="w-3.5 h-3.5" />
              </Link>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              {featuredSchemes.map((scheme) => {
                const isCentral = scheme.jurisdiction === "Central";
                return (
                  <div key={scheme.id} className="bg-white rounded-2xl p-6 border border-slate-200 shadow-xs flex flex-col justify-between hover:shadow-md transition-shadow">
                    <div>
                      <span className={`text-[10px] font-bold uppercase px-2 py-0.5 rounded border ${
                        isCentral ? "text-orange-800 bg-orange-50 border-orange-200" : "text-teal-800 bg-teal-50 border-teal-200"
                      }`}>
                        {isCentral ? t("badge_central") : t("badge_state")}
                      </span>
                      <h3 className="text-base font-bold text-[#0f2b48] mt-2">
                        {getSchemeName(scheme, lang)}
                      </h3>
                      <p className="text-xs text-slate-600 mt-2 leading-relaxed">
                        {getSchemeDescription(scheme, lang)}
                      </p>
                    </div>
                    <div className="pt-4 mt-4 border-t border-slate-100 flex items-center justify-between">
                      <span className="text-xs font-bold text-slate-700">
                        {getSchemeBenefits(scheme, lang)}
                      </span>
                      <Link
                        href={`/apply?id=${scheme.id}`}
                        className="text-xs font-bold text-teal-700 hover:text-teal-900 inline-flex items-center gap-1 cursor-pointer"
                      >
                        {t("btn_prepare_app")} <ArrowRight className="w-3 h-3" />
                      </Link>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </section>
      </main>

      <Footer />
    </div>
  );
}
