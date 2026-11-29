"use client";

import React, { useState } from "react";
import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { Menu, X, Sparkles, Globe, User } from "lucide-react";
import { useLanguage, Language } from "@/context/LanguageContext";

export default function Navbar() {
  const pathname = usePathname();
  const router = useRouter();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const { lang, setLang, t } = useLanguage();
  const [currentUser, setCurrentUser] = useState<{ fullName?: string; email?: string } | null>(null);

  React.useEffect(() => {
    try {
      const token = localStorage.getItem("schemekart_auth_token");
      const user = localStorage.getItem("schemekart_user_details");
      if (token && user) {
        setCurrentUser(JSON.parse(user));
      } else {
        setCurrentUser(null);
        if (pathname !== "/login") {
          router.replace("/login");
        }
      }
    } catch {
      if (pathname !== "/login") {
        router.replace("/login");
      }
    }
  }, [pathname, router]);

  const navLinks = [
    { href: "/", label: t("nav_home") },
    { href: "/discover", label: t("nav_discover") },
    { href: "/schemes", label: t("nav_schemes") },
    { href: "/profile", label: t("nav_profile") },
    { href: "/how-it-works", label: t("nav_how_it_works") },
    { href: "/about", label: t("nav_about") },
  ];

  const languages: { code: Language; label: string }[] = [
    { code: "en", label: "English" },
    { code: "ta", label: "தமிழ்" },
    { code: "hi", label: "हिन्दी" },
  ];

  return (
    <header className="sticky top-0 z-50 w-full bg-white/95 backdrop-blur-md border-b border-slate-200/90 shadow-xs">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 w-full">
        <div className="h-20 flex items-center justify-between gap-4">
          
          {/* Left: Brand Identity (Fixed & Stable) */}
          <Link href="/" className="flex items-center gap-3 shrink-0 group select-none">
            <div className="w-11 h-11 rounded-xl bg-white border border-slate-200/90 shadow-xs flex items-center justify-center p-1 group-hover:scale-105 group-hover:border-teal-500/50 transition-all overflow-hidden shrink-0">
              <img
                src="/logo.png"
                alt="SchemeKart Logo"
                className="w-full h-full object-contain"
              />
            </div>
            <div className="flex flex-col">
              <div className="flex items-center gap-2 leading-none">
                <span className="text-lg font-bold tracking-tight text-[#0f2b48]">
                  SchemeKart <span className="text-teal-600 font-extrabold">AI</span>
                </span>
                <span className="hidden sm:inline-flex items-center px-2 py-0.5 rounded text-[10px] font-bold uppercase tracking-wider bg-teal-50 text-teal-800 border border-teal-200/80">
                  {t("brand_scope_pill")}
                </span>
              </div>
              <p className="text-[10px] sm:text-[11px] text-slate-500 font-medium tracking-normal mt-0.5 sm:mt-1 truncate max-w-[170px] sm:max-w-none">
                {t("brand_tagline")}
              </p>
            </div>
          </Link>

          {/* Center: Main Navigation Menu */}
          <nav className="hidden lg:flex items-center gap-1 xl:gap-2">
            {navLinks.map((link) => {
              const isActive = pathname === link.href;
              return (
                <Link
                  key={link.href}
                  href={link.href}
                  className={`px-3 py-2 rounded-lg text-xs font-semibold tracking-wide transition-all ${
                    isActive
                      ? "text-[#0f2b48] bg-slate-100 font-bold shadow-2xs"
                      : "text-slate-600 hover:text-[#0f2b48] hover:bg-slate-50"
                  }`}
                >
                  {link.label}
                </Link>
              );
            })}
          </nav>

          {/* Right: Controls & Language Selector (Rock-Solid Permanent Layout for Laptop/Desktop) */}
          <div className="hidden lg:flex items-center gap-3 shrink-0">
            {/* Trilingual Language Selector with Stable Button Widths */}
            <div className="flex items-center bg-slate-100 p-1 rounded-xl border border-slate-200 text-xs font-semibold">
              <Globe className="w-3.5 h-3.5 text-slate-400 ml-1.5 mr-1 shrink-0" />
              {languages.map((l) => (
                <button
                  key={l.code}
                  type="button"
                  onClick={() => setLang(l.code)}
                  className={`w-16 py-1 rounded-lg transition-all text-center cursor-pointer ${
                    lang === l.code
                      ? "bg-white text-[#0f2b48] shadow-xs font-bold"
                      : "text-slate-600 hover:text-slate-900"
                  }`}
                >
                  {l.label}
                </button>
              ))}
            </div>

            {/* Citizen Profile / Login Button */}
            <Link
              href={currentUser ? "/profile" : "/login"}
              className={`inline-flex items-center gap-1.5 px-3 py-2 rounded-xl text-xs font-bold transition-all border ${
                pathname === "/profile" || pathname === "/login"
                  ? "bg-teal-50 border-teal-300 text-teal-800 shadow-2xs"
                  : "bg-white border-slate-200 text-slate-700 hover:bg-slate-50 hover:text-[#0f2b48]"
              }`}
            >
              <User className="w-3.5 h-3.5 text-teal-700" />
              <span>
                {currentUser?.fullName
                  ? currentUser.fullName.split(" ")[0]
                  : (lang === "ta" ? "உள்நுழைவு" : lang === "hi" ? "लॉगिन" : "Login")}
              </span>
            </Link>

            {/* Primary Action Button */}
            <Link
              href="/discover"
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-bold text-white bg-[#0f2b48] hover:bg-[#0b1f35] shadow-xs transition-all tracking-wide active:scale-98 cursor-pointer"
            >
              <Sparkles className="w-3.5 h-3.5 text-teal-300" />
              <span>{t("nav_find_schemes")}</span>
            </Link>
          </div>

          {/* Mobile Right Controls: Language & Menu Toggle */}
          <div className="flex items-center lg:hidden gap-1.5">
            <Link
              href="/profile"
              className="p-1.5 rounded-lg bg-slate-100 border border-slate-200 text-slate-700"
              title="Citizen Profile"
            >
              <User className="w-4 h-4 text-teal-700" />
            </Link>

            <div className="flex items-center bg-slate-100 p-0.5 rounded-lg border border-slate-200 text-xs font-bold">
              {languages.map((l) => (
                <button
                  key={l.code}
                  type="button"
                  onClick={() => setLang(l.code)}
                  className={`px-2 py-0.5 rounded-md text-[11px] ${
                    lang === l.code ? "bg-white text-[#0f2b48] shadow-2xs font-extrabold" : "text-slate-500"
                  }`}
                >
                  {l.code === "en" ? "EN" : l.code === "ta" ? "தமிழ்" : "हिन्दी"}
                </button>
              ))}
            </div>

            <button
              type="button"
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              className="p-2 rounded-xl text-slate-700 hover:bg-slate-100 border border-slate-200 transition-colors"
              aria-label="Toggle navigation menu"
            >
              {mobileMenuOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
            </button>
          </div>
        </div>

        {/* Mobile Navigation Drawer */}
        {mobileMenuOpen && (
          <div className="lg:hidden border-t border-slate-200 py-4 px-2 space-y-3 bg-white animate-fade-in">
            <nav className="flex flex-col space-y-1">
              {navLinks.map((link) => {
                const isActive = pathname === link.href;
                return (
                  <Link
                    key={link.href}
                    href={link.href}
                    onClick={() => setMobileMenuOpen(false)}
                    className={`px-3 py-2 rounded-lg text-xs font-semibold ${
                      isActive ? "bg-slate-100 text-[#0f2b48] font-bold" : "text-slate-600 hover:bg-slate-50"
                    }`}
                  >
                    {link.label}
                  </Link>
                );
              })}
            </nav>

            <div className="pt-2 border-t border-slate-100">
              <Link
                href="/discover"
                onClick={() => setMobileMenuOpen(false)}
                className="w-full flex items-center justify-center gap-2 py-2.5 rounded-xl bg-[#0f2b48] text-white text-xs font-bold shadow-xs"
              >
                <Sparkles className="w-3.5 h-3.5 text-teal-300" />
                <span>{t("nav_find_schemes")}</span>
              </Link>
            </div>
          </div>
        )}
      </div>
    </header>
  );
}
