"use client";

import React from "react";
import Link from "next/link";
import { Compass, ShieldCheck } from "lucide-react";
import { useLanguage } from "@/context/LanguageContext";

export default function Footer() {
  const { t } = useLanguage();

  return (
    <footer className="bg-slate-950 text-slate-400 py-12 border-t border-slate-800 text-xs">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8 pb-10 border-b border-slate-800/80">
          {/* Col 1 */}
          <div className="space-y-3 md:col-span-1">
            <div className="flex items-center gap-2.5">
              <div className="w-8 h-8 rounded-lg bg-white border border-slate-700 flex items-center justify-center p-0.5 overflow-hidden">
                <img
                  src="/logo.png"
                  alt="SchemeKart Logo"
                  className="w-full h-full object-contain"
                />
              </div>
              <span className="text-base font-bold text-white">SchemeKart AI</span>
            </div>
            <p className="text-slate-400 leading-relaxed text-xs">
              {t("footer_desc")}
            </p>
          </div>

          {/* Col 2: Navigation */}
          <div>
            <h4 className="text-xs font-bold uppercase tracking-wider text-white mb-3">{t("footer_quick_links")}</h4>
            <ul className="space-y-2 text-slate-400">
              <li><Link href="/" className="hover:text-white transition-colors">{t("nav_home")}</Link></li>
              <li><Link href="/discover" className="hover:text-white transition-colors">{t("nav_discover")}</Link></li>
              <li><Link href="/schemes" className="hover:text-white transition-colors">{t("nav_schemes")}</Link></li>
              <li><Link href="/how-it-works" className="hover:text-white transition-colors">{t("nav_how_it_works")}</Link></li>
              <li><Link href="/about" className="hover:text-white transition-colors">{t("nav_about")}</Link></li>
            </ul>
          </div>

          {/* Col 3: Key Welfare Categories */}
          <div>
            <h4 className="text-xs font-bold uppercase tracking-wider text-white mb-3">{t("cat_all")}</h4>
            <ul className="space-y-2 text-slate-400">
              <li>{t("cat_agriculture")} (PM-KISAN / KAVIADP)</li>
              <li>{t("cat_business")} (MUDRA / UYEGP / NEEDS)</li>
              <li>{t("cat_education")} (Pudhumai Penn / CSSS)</li>
              <li>{t("cat_healthcare")} (Ayushman Bharat / CMCHIS)</li>
              <li>{t("cat_family")} (Magalir Urimai Thogai)</li>
            </ul>
          </div>

          {/* Col 4: Trust & Transparency */}
          <div className="space-y-2">
            <h4 className="text-xs font-bold uppercase tracking-wider text-white mb-3">{t("footer_civic")}</h4>
            <div className="flex items-start gap-2 text-slate-400">
              <ShieldCheck className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
              <span>100% verified links to official .gov.in and .nic.in portals.</span>
            </div>
            <p className="text-[11px] text-slate-500 pt-2">
              {t("footer_disclaimer")}
            </p>
          </div>
        </div>

        <div className="pt-6 flex flex-col sm:flex-row items-center justify-between gap-3 text-slate-500 text-[11px]">
          <p>{t("footer_copyright")}</p>
          <div className="flex items-center gap-4">
            <span className="text-emerald-400">● 72 Verified Schemes Active</span>
            <span>English • தமிழ் • हिन्दी</span>
          </div>
        </div>
      </div>
    </footer>
  );
}
