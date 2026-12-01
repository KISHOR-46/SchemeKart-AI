"use client";

import React, { useState, useEffect, useRef } from "react";
import { useRouter } from "next/navigation";
import Image from "next/image";
import {
  User,
  ShieldCheck,
  Mail,
  Phone,
  Lock,
  ArrowRight,
  CheckCircle2,
  AlertCircle,
  Sparkles,
  ExternalLink,
  RotateCcw,
  Globe,
  Building2,
  ChevronRight,
  ChevronDown,
  Users
} from "lucide-react";
import { useLanguage, Language } from "@/context/LanguageContext";
import { INDIAN_STATES_DISTRICTS, ALL_INDIAN_STATES } from "@/data/indian_states";
import { API_BASE } from "@/config/api";
import GeometricBackground from "@/components/GeometricBackground";

export default function LoginPage() {
  const router = useRouter();
  const { lang, setLang, t } = useLanguage();

  // Step 1 = Details Input, Step 2 = 4-digit Code Verification
  const [step, setStep] = useState<1 | 2>(1);

  // Form Fields
  const [fullName, setFullName] = useState("");
  const [guardianName, setGuardianName] = useState("");
  const [selectedState, setSelectedState] = useState("Tamil Nadu");
  const [selectedDistrict, setSelectedDistrict] = useState("Chennai");
  const [email, setEmail] = useState("");
  const [mobile, setMobile] = useState("");

  // OTP State (4 digits)
  const [otp, setOtp] = useState(["", "", "", ""]);
  const otpInputRefs = [
    useRef<HTMLInputElement>(null),
    useRef<HTMLInputElement>(null),
    useRef<HTMLInputElement>(null),
    useRef<HTMLInputElement>(null),
  ];

  // UI / Status States
  const [loading, setLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [successMsg, setSuccessMsg] = useState<string | null>(null);
  const [resendTimer, setResendTimer] = useState(60);
  const [fallbackCode, setFallbackCode] = useState<string | null>(null);
  const [emailSent, setEmailSent] = useState<boolean>(false);

  const languages: { code: Language; label: string }[] = [
    { code: "en", label: "English" },
    { code: "ta", label: "தமிழ்" },
    { code: "hi", label: "हिन्दी" },
  ];

  // If already authenticated and not explicitly trying to switch account, redirect to home
  useEffect(() => {
    try {
      const token = localStorage.getItem("schemekart_auth_token");
      if (token && window.location.search.indexOf("logout=true") === -1) {
        router.replace("/");
      }
    } catch {
      // storage
    }
  }, [router]);

  // Pre-warm cloud backend on mount so OTP request is fast even after Render free-tier sleep
  useEffect(() => {
    fetch(`${API_BASE}/api/health`).catch(() => {
      // Ignore background wake-up failures
    });
  }, []);

  // Ensure body background matches dark theme and strictly lock page from scrolling on laptop/desktop
  useEffect(() => {
    const prevBg = document.body.style.backgroundColor;
    const prevBodyOverflow = document.body.style.overflow;
    const prevHtmlOverflow = document.documentElement.style.overflow;

    document.body.style.backgroundColor = "#020b12";
    if (typeof window !== "undefined" && window.innerWidth >= 640) {
      document.body.style.overflow = "hidden";
      document.documentElement.style.overflow = "hidden";
    }

    return () => {
      document.body.style.backgroundColor = prevBg;
      document.body.style.overflow = prevBodyOverflow;
      document.documentElement.style.overflow = prevHtmlOverflow;
    };
  }, []);

  // Update district dropdown automatically whenever state changes
  useEffect(() => {
    const districts = INDIAN_STATES_DISTRICTS[selectedState] || [];
    if (districts.length > 0) {
      setSelectedDistrict(districts[0]);
    } else {
      setSelectedDistrict("");
    }
  }, [selectedState]);

  // Countdown timer for code resend
  useEffect(() => {
    let interval: any = null;
    if (step === 2 && resendTimer > 0) {
      interval = setInterval(() => {
        setResendTimer((prev) => prev - 1);
      }, 1000);
    }
    return () => clearInterval(interval);
  }, [step, resendTimer]);

  // Focus the first OTP input when moving to Step 2
  useEffect(() => {
    if (step === 2) {
      setTimeout(() => {
        otpInputRefs[0].current?.focus();
      }, 150);
    }
  }, [step]);

  // Handle Step 1 Submit: Send OTP to user's Gmail
  const handleSendCode = async (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    setErrorMsg(null);
    setLoading(true);

    try {
      const response = await fetch(`${API_BASE}/api/auth/send-otp`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          fullName: fullName.trim(),
          guardianName: guardianName.trim(),
          state: selectedState,
          district: selectedDistrict,
          email: email.trim(),
          mobile: mobile.trim(),
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Failed to generate verification code.");
      }

      setStep(2);
      setOtp(["", "", "", ""]);
      setResendTimer(60);
      setEmailSent(data.email_sent);
      setFallbackCode(data.fallback_code || null);

      if (data.email_sent) {
        setSuccessMsg(
          lang === "ta"
            ? `சரிபார்ப்புக் குறியீடு உங்கள் ஜிமெயிலுக்கு (${email}) அனுப்பப்பட்டுள்ளது.`
            : lang === "hi"
            ? `सत्यापन कोड आपके जीमेल (${email}) पर भेज दिया गया है।`
            : `Verification code dispatched to your Gmail (${email}). Please check your inbox.`
        );
      } else {
        setSuccessMsg(
          lang === "ta"
            ? `குறியீடு தயார்! கீழே உள்ள குறியீட்டைப் பயன்படுத்தி உடனடியாக உள்நுழையவும்.`
            : lang === "hi"
            ? `कोड तैयार है! कृपया नीचे दिए गए कोड से तुरंत लॉगिन करें।`
            : `Verification code generated! Code available below for instant login.`
        );
      }
    } catch (err: any) {
      setErrorMsg(err.message || "An error occurred while contacting the server.");
    } finally {
      setLoading(false);
    }
  };

  // Handle OTP digit entry with auto-focus advance
  const handleOtpChange = (index: number, value: string) => {
    const cleanVal = value.replace(/\D/g, "");
    if (!cleanVal) {
      const updated = [...otp];
      updated[index] = "";
      setOtp(updated);
      return;
    }

    const updated = [...otp];
    updated[index] = cleanVal[cleanVal.length - 1];
    setOtp(updated);

    if (index < 3 && cleanVal) {
      otpInputRefs[index + 1].current?.focus();
    }
  };

  const handleOtpKeyDown = (index: number, e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Backspace" && !otp[index] && index > 0) {
      otpInputRefs[index - 1].current?.focus();
    }
  };

  // Handle Step 2 Submit: Verify OTP & Authenticate in Database -> Land on Home Page
  const handleVerifyCode = async (e: React.FormEvent) => {
    e.preventDefault();
    setErrorMsg(null);
    const codeString = otp.join("");
    if (codeString.length !== 4) {
      setErrorMsg(
        lang === "ta"
          ? "தயவுசெய்து 4-இலக்க சரிபார்ப்புக் குறியீட்டை முழுமையாக உள்ளிடவும்."
          : lang === "hi"
          ? "कृपया पूरा 4-अंकीय सत्यापन कोड दर्ज करें।"
          : "Please enter the complete 4-digit verification code."
      );
      return;
    }

    setLoading(true);

    try {
      const response = await fetch(`${API_BASE}/api/auth/verify-otp`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email: email.trim(),
          code: codeString,
          fullName: fullName.trim(),
          guardianName: guardianName.trim(),
          state: selectedState,
          district: selectedDistrict,
          mobile: mobile.trim(),
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Invalid verification code.");
      }

      // Save login session and user details
      if (typeof window !== "undefined") {
        localStorage.setItem("schemekart_auth_token", data.token);
        localStorage.setItem("schemekart_user_details", JSON.stringify(data.citizen));
        localStorage.setItem("schemekart_citizen_profile_id", data.citizen.citizenId);
      }

      setSuccessMsg(
        lang === "ta"
          ? "உள்நுழைவு வெற்றிகரமானது! முகப்புப் பக்கத்திற்கு அழைத்துச் செல்கிறது..."
          : lang === "hi"
          ? "लॉगिन सफल! होम पेज पर ले जाया जा रहा है..."
          : "Authentication successful! Entering SchemeKart..."
      );

      // Land directly on the Home page (/)
      setTimeout(() => {
        router.push("/");
      }, 700);
    } catch (err: any) {
      setErrorMsg(err.message || "Verification failed. Please check the code.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="h-full min-h-[100dvh] sm:h-screen sm:max-h-screen w-full flex flex-col justify-between items-center bg-[#020b12] text-slate-100 font-sans relative overflow-y-auto sm:overflow-hidden select-none selection:bg-teal-500 selection:text-white">
      
      {/* High-End Dynamic Geometric Perspective Background with Canvas Animation - Strictly Fixed to Viewport */}
      <div className="fixed inset-0 pointer-events-none z-0 overflow-hidden">
        {/* User-Selected Geometric 3D Cube Perspective Image as Base */}
        <div 
          className="absolute inset-0 bg-cover bg-center bg-no-repeat opacity-45 mix-blend-screen"
          style={{
            backgroundImage: "url('/login_bg.jpg')",
          }}
        />

        {/* Live 3D Neon Tunnel & Cyber Starfield Canvas */}
        <GeometricBackground />

        {/* Dynamic Glowing Nebulae around borders */}
        <div className="absolute -top-32 left-1/2 -translate-x-1/2 w-[850px] h-[520px] bg-gradient-to-b from-teal-500/20 via-cyan-500/10 to-transparent rounded-full blur-[130px] pointer-events-none" />
        <div className="absolute -bottom-40 right-1/4 w-[700px] h-[480px] bg-teal-600/15 rounded-full blur-[140px] pointer-events-none" />

        {/* Subtle Vignette on edges so the card in the center pops with crisp contrast */}
        <div className="absolute inset-0 bg-gradient-to-t from-[#020b12]/60 via-transparent to-[#020b12]/40 pointer-events-none" />
      </div>

      {/* Floating Top Bar (Language Switcher Only - No Navbar) */}
      <div className="w-full max-w-5xl mx-auto px-4 pt-2.5 sm:pt-3 flex items-center justify-between z-10 flex-shrink-0">
        {/* Official Civic Badge with live status beacon */}
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-slate-900/70 backdrop-blur-md border border-slate-700/80 shadow-lg text-[10px] font-bold text-slate-200">
          <span className="relative flex h-2 w-2">
            <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-teal-400 opacity-75"></span>
            <span className="relative inline-flex rounded-full h-2 w-2 bg-teal-500"></span>
          </span>
          <Building2 className="w-3 h-3 text-teal-400" />
          <span className="hidden sm:inline">Official Citizen Access Gateway</span>
          <span className="sm:hidden">Govt Gateway</span>
        </div>

        {/* Language Selector Pill */}
        <div className="flex items-center bg-slate-900/70 backdrop-blur-md p-0.5 rounded-xl border border-slate-700/80 shadow-lg">
          <div className="flex items-center px-1.5 text-slate-400">
            <Globe className="w-3 h-3 text-teal-400" />
          </div>
          {languages.map((l) => (
            <button
              key={l.code}
              type="button"
              onClick={() => setLang(l.code)}
              className={`px-2 py-0.5 text-[11px] rounded-lg font-bold transition-all cursor-pointer ${
                lang === l.code
                  ? "bg-teal-600 text-white shadow-md shadow-teal-900/50"
                  : "text-slate-300 hover:text-white hover:bg-slate-800/80"
              }`}
            >
              {l.label}
            </button>
          ))}
        </div>
      </div>

      {/* Main Login Card Center Container */}
      <main className="w-full max-w-xl mx-auto px-4 py-1 my-auto z-10 flex-shrink-0">
        
        {/* Brand Identity Header */}
        <div className="text-center mb-2.5">
          <div className="inline-flex items-center justify-center w-11 h-11 sm:w-12 sm:h-12 rounded-xl bg-white border border-teal-500/30 shadow-xl shadow-teal-500/20 p-1.5 mb-1.5 group hover:scale-105 transition-all duration-300 ring-4 ring-teal-500/10">
            <img
              src="/logo.png"
              alt="SchemeKart AI Logo"
              className="w-full h-full object-contain"
            />
          </div>

          <h1 className="text-xl sm:text-2xl font-extrabold text-white tracking-tight flex items-center justify-center gap-1.5 drop-shadow-md">
            <span>SchemeKart</span>
            <span className="text-teal-400 font-black">AI</span>
          </h1>

          <p className="text-[11px] text-slate-300 font-medium mt-0.5">
            {lang === "ta"
              ? "இந்திய அரசு மற்றும் தமிழ்நாடு அரசு நலத்திட்ட நுழைவு வாயில்"
              : lang === "hi"
              ? "भारत सरकार एवं तमिलनाडु सरकारी योजना नागरिक पोर्टल"
              : "Autonomous Citizen Welfare Discovery Gateway"}
          </p>
        </div>

        {/* Card Box with Crisp 100% Solid Pure White Background */}
        <div 
          className="rounded-2xl sm:rounded-3xl border border-slate-200/90 shadow-2xl shadow-black/60 p-4 sm:p-5 transition-all duration-300 text-slate-900 relative overflow-hidden"
          style={{ backgroundColor: "#ffffff" }}
        >
          
          {/* Subtle top rim accent bar */}
          <div className="absolute top-0 inset-x-0 h-1 bg-gradient-to-r from-teal-500 via-cyan-400 to-[#0f2b48]" />
          
          {/* Step Indicator Header */}
          <div className="flex items-center justify-between border-b border-slate-100 pb-2 mb-3">
            <div className="flex items-center gap-1.5">
              <span
                className={`w-6 h-6 rounded-full text-[11px] font-bold flex items-center justify-center transition-all ${
                  step === 1
                    ? "bg-[#0f2b48] text-white shadow-xs"
                    : "bg-teal-100 text-teal-800"
                }`}
              >
                1
              </span>
              <span className={`text-[11px] font-bold ${step === 1 ? "text-[#0f2b48]" : "text-slate-500"}`}>
                {lang === "ta" ? "விவரங்கள்" : lang === "hi" ? "विवरण" : "Citizen Details"}
              </span>

              <ChevronRight className="w-3 h-3 text-slate-300 mx-0.5" />

              <span
                className={`w-6 h-6 rounded-full text-[11px] font-bold flex items-center justify-center transition-all ${
                  step === 2
                    ? "bg-[#0f2b48] text-white shadow-xs"
                    : "bg-slate-100 text-slate-400"
                }`}
              >
                2
              </span>
              <span className={`text-[11px] font-bold ${step === 2 ? "text-[#0f2b48]" : "text-slate-500"}`}>
                {lang === "ta" ? "சரிபார்ப்பு" : lang === "hi" ? "सत्यापन" : "Security Code"}
              </span>
            </div>

            <span className="text-[10px] font-semibold text-teal-800 bg-teal-50 px-2 py-0.5 rounded-full border border-teal-200">
              {step === 1 ? "Step 1 of 2" : "Step 2 of 2"}
            </span>
          </div>

          {/* Error Message Box */}
          {errorMsg && (
            <div className="mb-3 p-2.5 rounded-xl bg-rose-50 border border-rose-200 text-rose-800 text-[11px] font-semibold flex items-start gap-2 animate-fade-in">
              <AlertCircle className="w-3.5 h-3.5 text-rose-600 shrink-0 mt-0.5" />
              <span className="leading-tight">{errorMsg}</span>
            </div>
          )}

          {/* Success Message Box */}
          {successMsg && (
            <div className="mb-3 p-2.5 rounded-xl bg-emerald-50 border border-emerald-200 text-emerald-800 text-[11px] font-semibold flex items-center gap-2 animate-fade-in">
              <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600 shrink-0" />
              <span>{successMsg}</span>
            </div>
          )}

          {/* ============================================================= */}
          {/* STEP 1: CITIZEN REGISTRATION DETAILS FORM                      */}
          {/* ============================================================= */}
          {step === 1 && (
            <form onSubmit={handleSendCode} className="space-y-2.5 animate-fade-in">
              
              {/* Row 1: Citizen Full Name & Father/Guardian Name */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                <div>
                  <label className="block text-[11px] font-bold text-slate-800 uppercase tracking-wider mb-1">
                    {lang === "ta" ? "முழு பெயர் (ஆதார்)" : lang === "hi" ? "नागरिक का नाम" : "Citizen Full Name"}
                    <span className="text-rose-500 ml-1 font-bold">*</span>
                  </label>
                  <div className="relative group">
                    <User className="w-3.5 h-3.5 text-teal-600 transition-colors absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none" />
                    <input
                      type="text"
                      required
                      placeholder="e.g. Ramasamy M"
                      value={fullName}
                      onChange={(e) => setFullName(e.target.value)}
                      className="w-full text-xs sm:text-sm pl-9 pr-3 py-2 rounded-xl border border-slate-300 bg-slate-50/70 hover:bg-white hover:border-teal-500 focus:bg-white focus:border-teal-600 focus:ring-3 focus:ring-teal-100 shadow-xs focus:outline-hidden transition-all text-slate-900 font-semibold placeholder:text-slate-400 placeholder:font-normal"
                    />
                  </div>
                </div>

                <div>
                  <label className="block text-[11px] font-bold text-slate-800 uppercase tracking-wider mb-1">
                    {lang === "ta" ? "தந்தை / கணவர் பெயர்" : lang === "hi" ? "पिता / पति का नाम" : "Father / Guardian Name"}
                    <span className="text-rose-500 ml-1 font-bold">*</span>
                  </label>
                  <div className="relative group">
                    <Users className="w-3.5 h-3.5 text-teal-600 transition-colors absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none" />
                    <input
                      type="text"
                      required
                      placeholder="e.g. Muthusamy K"
                      value={guardianName}
                      onChange={(e) => setGuardianName(e.target.value)}
                      className="w-full text-xs sm:text-sm pl-9 pr-3 py-2 rounded-xl border border-slate-300 bg-slate-50/70 hover:bg-white hover:border-teal-500 focus:bg-white focus:border-teal-600 focus:ring-3 focus:ring-teal-100 shadow-xs focus:outline-hidden transition-all text-slate-900 font-semibold placeholder:text-slate-400 placeholder:font-normal"
                    />
                  </div>
                </div>
              </div>

              {/* Row 2: State & District Dynamic Dropdowns */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                <div>
                  <label className="block text-[11px] font-bold text-slate-800 uppercase tracking-wider mb-1">
                    {lang === "ta" ? "மாநிலம்" : lang === "hi" ? "राज्य" : "State"}
                    <span className="text-rose-500 ml-1 font-bold">*</span>
                  </label>
                  <div className="relative group">
                    <select
                      value={selectedState}
                      onChange={(e) => setSelectedState(e.target.value)}
                      className="w-full text-xs sm:text-sm pl-3 pr-8 py-2 rounded-xl border border-slate-300 bg-slate-50/70 hover:bg-white hover:border-teal-500 focus:bg-white focus:border-teal-600 focus:ring-3 focus:ring-teal-100 shadow-xs focus:outline-hidden transition-all text-slate-900 font-semibold cursor-pointer appearance-none"
                    >
                      {ALL_INDIAN_STATES.map((st) => (
                        <option key={st} value={st}>
                          {st}
                        </option>
                      ))}
                    </select>
                    <ChevronDown className="w-3.5 h-3.5 text-teal-600 pointer-events-none absolute right-3 top-1/2 -translate-y-1/2" />
                  </div>
                </div>

                <div>
                  <label className="block text-[11px] font-bold text-slate-800 uppercase tracking-wider mb-1">
                    {lang === "ta" ? "மாவட்டம்" : lang === "hi" ? "जिला" : "District"}
                    <span className="text-rose-500 ml-1 font-bold">*</span>
                  </label>
                  <div className="relative group">
                    <select
                      value={selectedDistrict}
                      onChange={(e) => setSelectedDistrict(e.target.value)}
                      className="w-full text-xs sm:text-sm pl-3 pr-8 py-2 rounded-xl border border-slate-300 bg-slate-50/70 hover:bg-white hover:border-teal-500 focus:bg-white focus:border-teal-600 focus:ring-3 focus:ring-teal-100 shadow-xs focus:outline-hidden transition-all text-slate-900 font-semibold cursor-pointer appearance-none"
                    >
                      {(INDIAN_STATES_DISTRICTS[selectedState] || []).map((dst) => (
                        <option key={dst} value={dst}>
                          {dst}
                        </option>
                      ))}
                    </select>
                    <ChevronDown className="w-3.5 h-3.5 text-teal-600 pointer-events-none absolute right-3 top-1/2 -translate-y-1/2" />
                  </div>
                </div>
              </div>

              {/* Row 3: Email & Mobile Number */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                <div>
                  <label className="block text-[11px] font-bold text-slate-800 uppercase tracking-wider mb-1">
                    {lang === "ta" ? "ஜிமெயில் முகவரி" : lang === "hi" ? "जीमेल आईडी" : "Gmail Address"}
                    <span className="text-rose-500 ml-1 font-bold">*</span>
                  </label>
                  <div className="relative group">
                    <Mail className="w-3.5 h-3.5 text-teal-600 transition-colors absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none" />
                    <input
                      type="email"
                      required
                      placeholder="yourname@gmail.com"
                      value={email}
                      onChange={(e) => setEmail(e.target.value)}
                      className="w-full text-xs sm:text-sm pl-9 pr-3 py-2 rounded-xl border border-slate-300 bg-slate-50/70 hover:bg-white hover:border-teal-500 focus:bg-white focus:border-teal-600 focus:ring-3 focus:ring-teal-100 shadow-xs focus:outline-hidden transition-all text-slate-900 font-semibold placeholder:text-slate-400 placeholder:font-normal"
                    />
                  </div>
                </div>

                <div>
                  <label className="block text-[11px] font-bold text-slate-800 uppercase tracking-wider mb-1">
                    {lang === "ta" ? "அலைபேசி எண்" : lang === "hi" ? "मोबाइल नंबर" : "Phone Number"}
                    <span className="text-rose-500 ml-1 font-bold">*</span>
                  </label>
                  <div className="relative group">
                    <Phone className="w-3.5 h-3.5 text-teal-600 transition-colors absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none" />
                    <input
                      type="tel"
                      required
                      maxLength={10}
                      placeholder="10-digit number"
                      value={mobile}
                      onChange={(e) => setMobile(e.target.value.replace(/\D/g, ""))}
                      className="w-full text-xs sm:text-sm pl-9 pr-3 py-2 rounded-xl border border-slate-300 bg-slate-50/70 hover:bg-white hover:border-teal-500 focus:bg-white focus:border-teal-600 focus:ring-3 focus:ring-teal-100 shadow-xs focus:outline-hidden transition-all text-slate-900 font-mono font-semibold placeholder:text-slate-400 placeholder:font-normal"
                    />
                  </div>
                </div>
              </div>

              {/* Security Privacy Notice */}
              <div className="p-2 rounded-lg bg-teal-50/70 border border-teal-200 text-teal-950 text-[10.5px] flex items-start gap-2 leading-tight">
                <ShieldCheck className="w-3.5 h-3.5 text-teal-700 shrink-0 mt-0.5" />
                <span className="leading-snug">
                  {lang === "ta"
                    ? "பாதுகாப்பு: உங்கள் சான்றுகள் SQL தரவுத்தளத்தில் பாதுகாக்கப்படும்."
                    : lang === "hi"
                    ? "सुरक्षा: आपका विवरण SQL डेटाबेस में सुरक्षित रहेगा।"
                    : "Official Guarantee: Your credentials are encrypted & saved to database."}
                </span>
              </div>

              {/* Action Button */}
              <button
                type="submit"
                disabled={loading}
                className="w-full py-2.5 rounded-xl bg-[#0f2b48] hover:bg-[#0b1f35] text-white font-bold text-xs sm:text-sm shadow-md hover:shadow-lg transition-all flex items-center justify-center gap-2 cursor-pointer disabled:opacity-60 active:scale-99"
              >
                {loading ? (
                  <div className="flex items-center gap-2">
                    <div className="w-3.5 h-3.5 border-2 border-white border-t-transparent rounded-full animate-spin" />
                    <span>Processing & Dispatching Code...</span>
                  </div>
                ) : (
                  <>
                    <span>
                      {lang === "ta"
                        ? "4-இலக்க குறியீட்டைப் பெறுக"
                        : lang === "hi"
                        ? "4-अंकीय सत्यापन कोड प्राप्त करें"
                        : "Send Verification Code"}
                    </span>
                    <ArrowRight className="w-3.5 h-3.5 text-teal-300" />
                  </>
                )}
              </button>
            </form>
          )}

          {/* ============================================================= */}
          {/* STEP 2: 4-DIGIT CODE VERIFICATION                             */}
          {/* ============================================================= */}
          {step === 2 && (
            <form onSubmit={handleVerifyCode} className="space-y-3 animate-fade-in">
              
              {/* Notice Card: Fallback (if campus Wi-Fi blocks SMTP) or Live Gmail */}
              {fallbackCode ? (
                <div className="p-4 sm:p-5 rounded-2xl bg-amber-50/90 border border-amber-300 text-amber-950 shadow-xs">
                  <div className="flex items-start gap-3">
                    <div className="w-9 h-9 rounded-xl bg-amber-600 text-white flex items-center justify-center shrink-0 shadow-xs font-bold text-xs">
                      OTP
                    </div>
                    <div className="flex-1">
                      <div className="flex items-center justify-between">
                        <h3 className="font-bold text-sm text-amber-900">
                          Campus Wi-Fi Firewall Blocked Outbound Mail
                        </h3>
                        <span className="text-xs font-mono font-extrabold bg-amber-200 text-amber-950 px-2.5 py-0.5 rounded-full border border-amber-300">
                          Code: {fallbackCode}
                        </span>
                      </div>
                      <p className="text-xs text-amber-900/90 mt-1.5 leading-relaxed">
                        Your campus network blocks outgoing mail ports. The code was saved securely to the database. Use this code to log in, or connect to your <strong>Mobile Hotspot</strong> to receive emails directly in Gmail!
                      </p>

                      <div className="mt-3 flex items-center gap-2">
                        <button
                          type="button"
                          onClick={() => {
                            const digits = fallbackCode.split("");
                            setOtp(digits);
                          }}
                          className="px-3.5 py-1.5 bg-amber-700 hover:bg-amber-800 text-white rounded-lg text-xs font-bold shadow-xs transition-colors cursor-pointer"
                        >
                          Auto-Fill Code ({fallbackCode})
                        </button>
                      </div>
                    </div>
                  </div>
                </div>
              ) : (
                <div className="p-4 sm:p-5 rounded-2xl bg-teal-50/80 border border-teal-200 text-teal-950">
                  <div className="flex items-start gap-3">
                    <div className="w-9 h-9 rounded-xl bg-teal-600 text-white flex items-center justify-center shrink-0 shadow-xs">
                      <Mail className="w-5 h-5" />
                    </div>
                    <div className="flex-1">
                      <h3 className="font-bold text-sm text-[#0f2b48]">
                        {lang === "ta" ? "உங்கள் ஜிமெயில் இன்பாக்ஸைச் சரிபார்க்கவும்" : lang === "hi" ? "अपना जीमेल इनबॉक्स चेक करें" : "Check Your Gmail Inbox"}
                      </h3>
                      <p className="text-xs text-slate-600 mt-1 leading-relaxed">
                        {lang === "ta"
                          ? `4-இலக்க சரிபார்ப்புக் குறியீடு உங்கள் ஜிமெயிலுக்கு அனுப்பப்பட்டுள்ளது: `
                          : lang === "hi"
                          ? `4-अंकीय सत्यापन कोड आपके जीमेल पर भेजा गया है: `
                          : `We have dispatched your 4-digit verification code directly to: `}
                        <strong className="text-teal-900 font-mono font-bold">{email}</strong>
                      </p>

                      <div className="mt-3 flex items-center gap-2">
                        <a
                          href="https://mail.google.com"
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center gap-1.5 px-3 py-1.5 bg-[#0f2b48] hover:bg-[#0b1f35] text-white rounded-lg text-xs font-semibold shadow-xs transition-colors"
                        >
                          <span>Open Gmail</span>
                          <ExternalLink className="w-3.5 h-3.5 text-teal-300" />
                        </a>
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {/* 4-Digit Numeric Input Boxes */}
              <div className="text-center">
                <label className="block text-xs font-bold text-slate-800 uppercase tracking-wider mb-3">
                  {lang === "ta" ? "4-இலக்க சரிபார்ப்புக் குறியீட்டை உள்ளிடவும்" : lang === "hi" ? "4-अंकीय सत्यापन कोड दर्ज करें" : "Enter 4-Digit Verification Code"}
                </label>
                <div className="flex justify-center items-center gap-3 sm:gap-4 my-2">
                  {otp.map((digit, idx) => (
                    <input
                      key={idx}
                      ref={otpInputRefs[idx]}
                      type="text"
                      inputMode="numeric"
                      maxLength={1}
                      value={digit}
                      onChange={(e) => handleOtpChange(idx, e.target.value)}
                      onKeyDown={(e) => handleOtpKeyDown(idx, e)}
                      className="w-11 h-13 sm:w-12 sm:h-14 text-center text-xl sm:text-2xl font-mono font-extrabold rounded-xl border-2 border-slate-300 hover:border-teal-400 focus:border-teal-600 focus:ring-3 focus:ring-teal-100 bg-slate-50/80 focus:bg-white shadow-xs focus:outline-hidden transition-all text-slate-900 placeholder:text-slate-300"
                      placeholder="•"
                    />
                  ))}
                </div>
              </div>

              {/* Action Buttons */}
              <div className="space-y-3 pt-2">
                <button
                  type="submit"
                  disabled={loading || otp.join("").length !== 4}
                  className="w-full py-2.5 rounded-xl bg-teal-700 hover:bg-teal-800 text-white font-bold text-xs sm:text-sm shadow-md hover:shadow-lg transition-all flex items-center justify-center gap-2 cursor-pointer disabled:opacity-50 active:scale-99"
                >
                  {loading ? (
                    <div className="flex items-center gap-2">
                      <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                      <span>Verifying & Entering Website...</span>
                    </div>
                  ) : (
                    <>
                      <Lock className="w-4 h-4" />
                      <span>
                        {lang === "ta" ? "சரிபார்த்து இணையதளத்திற்குள் செல்க" : lang === "hi" ? "सत्यापित करें एवं वेबसाइट में प्रवेश करें" : "Verify Code & Enter SchemeKart"}
                      </span>
                    </>
                  )}
                </button>

                <div className="flex items-center justify-between text-xs text-slate-500 pt-2">
                  <button
                    type="button"
                    onClick={() => setStep(1)}
                    className="text-slate-600 hover:text-slate-900 font-semibold cursor-pointer flex items-center gap-1"
                  >
                    ← {lang === "ta" ? "விவரங்களை மாற்றுக" : lang === "hi" ? "विवरण बदलें" : "Edit Details"}
                  </button>

                  <button
                    type="button"
                    disabled={resendTimer > 0 || loading}
                    onClick={() => handleSendCode()}
                    className={`font-semibold cursor-pointer flex items-center gap-1 ${
                      resendTimer > 0 ? "text-slate-400 cursor-not-allowed" : "text-teal-700 hover:underline"
                    }`}
                  >
                    <RotateCcw className="w-3.5 h-3.5" />
                    {resendTimer > 0
                      ? `Resend in ${resendTimer}s`
                      : "Resend Code"}
                  </button>
                </div>
              </div>
            </form>
          )}

          {/* Privacy Security Note */}
          <div className="mt-3 pt-2 border-t border-slate-100 text-center">
            <p className="text-[10.5px] text-slate-400 flex items-center justify-center gap-1.5 font-medium">
              <Lock className="w-3 h-3 text-slate-400 shrink-0" />
              <span>256-Bit SSL Encrypted</span>
              <span className="text-slate-300 font-bold">•</span>
              <span>SchemeKart AI Official Welfare Network</span>
            </p>
          </div>
        </div>
      </main>

      {/* Minimal Discreet Bottom Footer */}
      <footer className="w-full text-center py-1.5 sm:py-2 px-4 z-10 flex-shrink-0">
        <p className="text-[9.5px] sm:text-[10px] text-slate-400 font-medium">
          © {new Date().getFullYear()} SchemeKart AI • Central & State Citizen Welfare Portal
        </p>
      </footer>
    </div>
  );
}
