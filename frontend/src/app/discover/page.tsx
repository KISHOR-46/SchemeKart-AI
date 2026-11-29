"use client";

import React, { useState, useEffect, useRef, Suspense } from "react";
import { useSearchParams } from "next/navigation";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";
import { useLanguage } from "@/context/LanguageContext";
import {
  Mic,
  MicOff,
  Search,
  Sparkles,
  ArrowRight,
  CheckCircle2,
  AlertCircle,
  HelpCircle,
  ExternalLink,
  ShieldCheck,
  FileText,
  RotateCcw,
  Calendar,
  Layers,
  ChevronDown,
  ChevronUp,
  Landmark,
  ArrowLeft
} from "lucide-react";
import Link from "next/link";
import { API_BASE } from "@/config/api";

interface FollowUpOption {
  label: string;
  value: string;
  label_ta?: string;
  label_hi?: string;
}

interface FollowUpData {
  question: string;
  question_ta?: string;
  question_hi?: string;
  options: FollowUpOption[];
}

interface SchemeDetails {
  scheme_id: string;
  jurisdiction: "Central" | "State";
  state: string;
  title: string;
  title_ta?: string;
  title_hi?: string;
  department: string;
  summary: string;
  summary_ta?: string;
  summary_hi?: string;
  financial_benefits: string;
  financial_benefits_ta?: string;
  financial_benefits_hi?: string;
  official_source: string;
  last_verified_on: string;
  required_documents: string[];
  official_notice: string;
}

interface SchemeEligibility {
  status: "Eligible" | "Potentially Eligible" | "Not Eligible" | "Insufficient Information";
  explanation: string;
  satisfied_conditions: string[];
  failed_conditions: string[];
  unknown_conditions: string[];
}

interface ApplicationStep {
  step: number;
  title: string;
  instructions: string;
}

interface ApplicationGuide {
  scheme_id: string;
  official_portal_url: string;
  mode: string;
  steps: ApplicationStep[];
  safety_advisory: string;
}

interface DiscoveredScheme {
  scheme_id: string;
  jurisdiction: "Central" | "State";
  relevance_score: number;
  match_reasons: string[];
  details: SchemeDetails;
  eligibility: SchemeEligibility;
  application_guide: ApplicationGuide;
}

interface ApiResponse {
  status: "completed" | "needs_clarification";
  need_analysis: any;
  follow_up: FollowUpData | null;
  discovered_schemes: DiscoveredScheme[];
  total_matches?: number;
}

function DiscoverContent() {
  const searchParams = useSearchParams();
  const initialQuery = searchParams.get("q") || "";
  const initialScope = (searchParams.get("scope") as "All" | "Central" | "State") || "All";

  const { lang, t } = useLanguage();
  const [selectedJurisdiction, setSelectedJurisdiction] = useState<"All" | "Central" | "State">(initialScope);
  const [inputText, setInputText] = useState(initialQuery);
  const [isListening, setIsListening] = useState(false);
  const [speechSupported, setSpeechSupported] = useState(true);
  const [speechNotice, setSpeechNotice] = useState<string | null>(null);

  // Workflow Pipeline State
  const [stage, setStage] = useState<"intake" | "analyzing" | "clarification" | "results">(
    initialQuery ? "analyzing" : "intake"
  );
  const [activeStep, setActiveStep] = useState<number>(0);
  const [currentFollowUp, setCurrentFollowUp] = useState<FollowUpData | null>(null);
  const [results, setResults] = useState<DiscoveredScheme[] | null>(null);
  const [contextState, setContextState] = useState<Record<string, any>>({
    jurisdiction: initialScope,
    state: "Tamil Nadu",
  });
  const [expandedScheme, setExpandedScheme] = useState<string | null>(null);

  const recognitionRef = useRef<any>(null);

  // Initialize Speech Recognition
  useEffect(() => {
    if (typeof window !== "undefined") {
      const SpeechRecognition =
        (window as any).SpeechRecognition || (window as any).webkitSpeechRecognition;

      if (SpeechRecognition) {
        const recognition = new SpeechRecognition();
        recognition.continuous = false;
        recognition.interimResults = false;
        recognition.lang = lang === "hi" ? "hi-IN" : lang === "ta" ? "ta-IN" : "en-IN";

        recognition.onresult = (event: any) => {
          const transcript = event.results[0][0].transcript;
          setInputText((prev) => (prev ? `${prev} ${transcript}` : transcript));
          setIsListening(false);
          setSpeechNotice(
            lang === "hi"
              ? "आवाज रिकॉर्डिंग प्राप्त हुई!"
              : lang === "ta"
              ? "குரல் பதிவு பெறப்பட்டது!"
              : "Voice input recognized!"
          );
          setTimeout(() => setSpeechNotice(null), 3000);
        };

        recognition.onerror = () => {
          setIsListening(false);
          setSpeechNotice(
            lang === "hi"
              ? "माइक्रोफ़ोन अनुपलब्ध है। कृपया टाइप करें।"
              : lang === "ta"
              ? "மைக்ரோஃபோன் கிடைக்கவில்லை. தட்டச்சு செய்யவும்."
              : "Microphone unavailable or unsupported. Please type."
          );
          setTimeout(() => setSpeechNotice(null), 3500);
        };

        recognition.onend = () => setIsListening(false);
        recognitionRef.current = recognition;
      } else {
        setSpeechSupported(false);
      }
    }
  }, [lang]);

  // If page loads with query in URL, auto-execute
  useEffect(() => {
    if (initialQuery) {
      executePipeline(initialQuery, { jurisdiction: initialScope, state: "Tamil Nadu" });
    }
  }, []);

  const toggleListening = () => {
    if (!speechSupported) {
      setSpeechNotice(
        lang === "hi"
          ? "इस ब्राउज़र में स्पीच रिकग्निशन समर्थित नहीं है।"
          : lang === "ta"
          ? "இந்த உலாவியில் குரல் உள்ளீடு ஆதரிக்கப்படவில்லை."
          : "Speech recognition unsupported in this browser."
      );
      setTimeout(() => setSpeechNotice(null), 3500);
      return;
    }
    if (isListening) {
      recognitionRef.current?.stop();
      setIsListening(false);
    } else {
      try {
        if (recognitionRef.current) {
          recognitionRef.current.lang = lang === "hi" ? "hi-IN" : lang === "ta" ? "ta-IN" : "en-IN";
          recognitionRef.current.start();
          setIsListening(true);
          setSpeechNotice(
            lang === "hi"
              ? "कृपया बोलें, सुन रहे हैं..."
              : lang === "ta"
              ? "பேசலாம்..."
              : "Listening..."
          );
        }
      } catch (err) {
        setIsListening(false);
      }
    }
  };

  const handleStartSearch = (overrideText?: string) => {
    const text = overrideText !== undefined ? overrideText : inputText;
    if (!text.trim()) return;
    setInputText(text);
    const updatedCtx = { ...contextState, jurisdiction: selectedJurisdiction };
    setContextState(updatedCtx);
    executePipeline(text, updatedCtx);
  };

  const executePipeline = async (queryText: string, currentContext: Record<string, any>) => {
    setStage("analyzing");
    setActiveStep(1);

    const t1 = setTimeout(() => setActiveStep(2), 600);
    const t2 = setTimeout(() => setActiveStep(3), 1200);
    const t3 = setTimeout(() => setActiveStep(4), 1700);

    try {
      const response = await fetch(`${API_BASE}/api/requirements/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          query: queryText,
          context: currentContext,
          language: lang,
        }),
      });

      if (!response.ok) throw new Error("API request failed");
      const data: ApiResponse = await response.json();

      setTimeout(() => {
        if (data.status === "needs_clarification" && data.follow_up) {
          setCurrentFollowUp(data.follow_up);
          setStage("clarification");
        } else {
          setResults(data.discovered_schemes);
          setStage("results");
        }
      }, 1900);
    } catch (err) {
      console.warn("API fallback:", err);
      setTimeout(() => {
        setResults([]);
        setStage("results");
      }, 1900);
    } finally {
      clearTimeout(t1);
      clearTimeout(t2);
      clearTimeout(t3);
    }
  };

  const handleSelectClarification = (opt: FollowUpOption) => {
    const updated = { ...contextState };
    if (opt.value === "female" || opt.value === "male") {
      updated.gender = opt.value;
      updated.category = "education";
      updated.studied_in_govt_school = true;
    } else {
      updated.category = opt.value;
    }
    setContextState(updated);
    const selectedLabel = lang === "hi" && opt.label_hi ? opt.label_hi : lang === "ta" && opt.label_ta ? opt.label_ta : opt.label;
    executePipeline(`${inputText} - ${selectedLabel}`, updated);
  };

  const getStatusBadge = (status: string) => {
    switch (status) {
      case "Eligible":
        return (
          <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-50 text-emerald-700 border border-emerald-200">
            <CheckCircle2 className="w-3.5 h-3.5" /> {t("status_eligible")}
          </span>
        );
      case "Potentially Eligible":
        return (
          <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-amber-50 text-amber-700 border border-amber-200">
            <HelpCircle className="w-3.5 h-3.5" /> {t("status_potentially")}
          </span>
        );
      case "Not Eligible":
        return (
          <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-rose-50 text-rose-700 border border-rose-200">
            <AlertCircle className="w-3.5 h-3.5" /> {t("status_not_eligible")}
          </span>
        );
      default:
        return (
          <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-slate-100 text-slate-700 border border-slate-200">
            {t("status_insufficient")}
          </span>
        );
    }
  };

  return (
    <div className="min-h-screen flex flex-col bg-[#f8fafc] text-slate-900 font-sans w-full overflow-x-hidden">
      <Navbar />

      <main className="flex-1 py-10 md:py-14">
        <div className="max-w-4xl mx-auto px-4 sm:px-6">
          {/* Header Card */}
          <div className="mb-8 flex items-center justify-between">
            <div>
              <Link href="/" className="inline-flex items-center gap-1 text-xs font-semibold text-slate-500 hover:text-teal-700 mb-2">
                <ArrowLeft className="w-3.5 h-3.5" /> Back to Home
              </Link>
              <div className="flex items-center gap-2 mb-1">
                <span className="text-[11px] font-bold uppercase tracking-wider text-teal-700 bg-teal-50 px-2.5 py-0.5 rounded-full border border-teal-200">
                  {t("disc_badge")}
                </span>
              </div>
              <h1 className="text-2xl sm:text-3xl font-extrabold text-[#0f2b48]">
                {t("disc_title")}
              </h1>
              <p className="text-xs sm:text-sm text-slate-600 mt-1">
                {t("disc_subtitle")}
              </p>
            </div>
          </div>

          {/* Input Box Section */}
          <div className="bg-white rounded-2xl shadow-md border border-slate-200 p-4 mb-8">
            <div className="relative">
              <textarea
                rows={3}
                value={inputText}
                onChange={(e) => setInputText(e.target.value)}
                placeholder={t("intake_placeholder")}
                className="w-full text-slate-800 placeholder-slate-400 resize-none border-none focus:outline-hidden text-sm sm:text-base p-2 bg-transparent"
              />

              {speechNotice && (
                <div className="absolute top-2 right-2 bg-slate-900 text-white text-xs px-3 py-1.5 rounded-lg shadow-md flex items-center gap-2">
                  <div className="w-2 h-2 rounded-full bg-teal-400 animate-ping"></div>
                  <span>{speechNotice}</span>
                </div>
              )}
            </div>

            <div className="pt-3 border-t border-slate-100 flex flex-wrap items-center justify-between gap-3">
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  onClick={toggleListening}
                  className={`inline-flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-semibold transition-all ${
                    isListening ? "bg-rose-600 text-white animate-pulse" : "bg-slate-100 hover:bg-slate-200 text-slate-700"
                  }`}
                >
                  {isListening ? <MicOff className="w-4 h-4" /> : <Mic className="w-4 h-4 text-teal-700" />}
                  <span>{isListening ? t("btn_listening") : t("btn_voice")}</span>
                </button>

                {inputText && (
                  <button
                    type="button"
                    onClick={() => { setInputText(""); setStage("intake"); setResults(null); }}
                    className="inline-flex items-center gap-1 px-3 py-2 text-xs font-medium text-slate-500 hover:bg-slate-100 rounded-lg"
                  >
                    <RotateCcw className="w-3.5 h-3.5" /> Clear
                  </button>
                )}
              </div>

              <button
                type="button"
                disabled={!inputText.trim()}
                onClick={() => handleStartSearch()}
                className={`inline-flex items-center gap-2 px-6 py-2.5 rounded-xl font-semibold text-xs sm:text-sm transition-all shadow-md ${
                  !inputText.trim()
                    ? "bg-slate-200 text-slate-400 cursor-not-allowed"
                    : "bg-[#0f2b48] hover:bg-[#0b1f35] text-white cursor-pointer"
                }`}
              >
                <Search className="w-4 h-4" />
                <span>{t("btn_find_schemes")}</span>
              </button>
            </div>
          </div>

          {/* Dynamic Workflow Stages */}

          {/* STAGE 1: Analyzing */}
          {stage === "analyzing" && (
            <div className="bg-white rounded-2xl border border-slate-200 p-8 text-center space-y-6 shadow-sm">
              <div className="w-14 h-14 mx-auto rounded-2xl bg-teal-50 border border-teal-200 text-teal-700 flex items-center justify-center">
                <Sparkles className="w-7 h-7 animate-spin" />
              </div>
              <div>
                <h3 className="text-base font-bold text-slate-900">
                  {t("disc_analyzing")}
                </h3>
                <p className="text-xs text-slate-500 mt-1 max-w-md mx-auto">
                  &ldquo;{inputText}&rdquo;
                </p>
              </div>

              <div className="max-w-md mx-auto grid grid-cols-2 sm:grid-cols-4 gap-2 text-[11px]">
                <div className={`p-2 rounded-xl border ${activeStep >= 1 ? "bg-teal-50 border-teal-300 text-teal-900 font-bold" : "bg-slate-50 border-slate-200 text-slate-400"}`}>
                  {lang === "hi" ? "1. जरूरत विश्लेषण" : lang === "ta" ? "1. தேவை பகுப்பாய்வு" : "1. Need Analysis"}
                </div>
                <div className={`p-2 rounded-xl border ${activeStep >= 2 ? "bg-teal-50 border-teal-300 text-teal-900 font-bold" : "bg-slate-50 border-slate-200 text-slate-400"}`}>
                  {lang === "hi" ? "2. योजना खोज" : lang === "ta" ? "2. திட்டம் கண்டறிதல்" : "2. Discovery"}
                </div>
                <div className={`p-2 rounded-xl border ${activeStep >= 3 ? "bg-teal-50 border-teal-300 text-teal-900 font-bold" : "bg-slate-50 border-slate-200 text-slate-400"}`}>
                  {lang === "hi" ? "3. पात्रता मूल्यांकन" : lang === "ta" ? "3. தகுதி சரிபார்ப்பு" : "3. Eligibility"}
                </div>
                <div className={`p-2 rounded-xl border ${activeStep >= 4 ? "bg-teal-50 border-teal-300 text-teal-900 font-bold" : "bg-slate-50 border-slate-200 text-slate-400"}`}>
                  {lang === "hi" ? "4. आवेदन मार्गदर्शन" : lang === "ta" ? "4. விண்ணப்ப வழிகாட்டி" : "4. Guidance"}
                </div>
              </div>
            </div>
          )}

          {/* STAGE 2: Follow-up Questions */}
          {stage === "clarification" && currentFollowUp && (
            <div className="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm space-y-5 animate-fade-in">
              <div className="p-4 rounded-xl bg-teal-50/80 border border-teal-200 flex items-start gap-3">
                <HelpCircle className="w-5 h-5 text-teal-700 mt-0.5 shrink-0" />
                <div>
                  <span className="text-[11px] font-bold uppercase tracking-wider text-teal-800">
                    {t("disc_clarify_title")}
                  </span>
                  <h3 className="text-base font-bold text-slate-900 mt-1">
                    {lang === "hi" && currentFollowUp.question_hi
                      ? currentFollowUp.question_hi
                      : lang === "ta" && currentFollowUp.question_ta
                      ? currentFollowUp.question_ta
                      : currentFollowUp.question}
                  </h3>
                  <p className="text-xs text-slate-600 mt-1">
                    {lang === "hi"
                      ? "सटीक सरकारी नियमों के मिलान के लिए अपनी परिस्थिति चुनें:"
                      : lang === "ta"
                      ? "சரியான அரசு திட்ட விதிகளுடன் பொருந்த உங்கள் நிலையை தேர்ந்தெடுக்கவும்:"
                      : "Select your exact situation to match verified government guidelines:"}
                  </p>
                </div>
              </div>

              <div className="grid grid-cols-1 gap-3">
                {currentFollowUp.options.map((opt, idx) => (
                  <button
                    key={idx}
                    type="button"
                    onClick={() => handleSelectClarification(opt)}
                    className="w-full text-left p-4 rounded-xl border border-slate-200 bg-white hover:border-teal-500 hover:bg-teal-50/40 transition-all flex items-center justify-between group shadow-2xs cursor-pointer"
                  >
                    <div className="flex items-center gap-3">
                      <span className="w-7 h-7 rounded-lg bg-slate-100 group-hover:bg-teal-600 group-hover:text-white flex items-center justify-center text-xs font-bold transition-colors">
                        {idx + 1}
                      </span>
                      <span className="text-sm font-semibold text-slate-800 group-hover:text-teal-950">
                        {lang === "hi" && opt.label_hi
                          ? opt.label_hi
                          : lang === "ta" && opt.label_ta
                          ? opt.label_ta
                          : opt.label}
                      </span>
                    </div>
                    <ArrowRight className="w-4 h-4 text-slate-400 group-hover:text-teal-700 transition-transform group-hover:translate-x-1" />
                  </button>
                ))}
              </div>
            </div>
          )}

          {/* STAGE 3: Results */}
          {stage === "results" && (
            <div className="space-y-6 animate-fade-in">
              <div className="flex items-center justify-between border-b border-slate-200 pb-3">
                <div>
                  <h2 className="text-lg font-bold text-[#0f2b48]">
                    {t("disc_results_found")}
                  </h2>
                  <p className="text-xs text-slate-500">
                    Found {results ? results.length : 0} verified schemes tailored to your criteria
                  </p>
                </div>
                <button
                  type="button"
                  onClick={() => setStage("clarification")}
                  className="text-xs font-semibold text-teal-700 hover:text-teal-900 inline-flex items-center gap-1"
                >
                  <RotateCcw className="w-3.5 h-3.5" /> Adjust Criteria
                </button>
              </div>

              {results && results.length > 0 ? (
                <div className="space-y-4">
                  {results.map((item) => {
                    const isExpanded = expandedScheme === item.scheme_id;
                    const isCentral = item.details.jurisdiction === "Central";
                    const displayTitle =
                      lang === "hi" && item.details.title_hi
                        ? item.details.title_hi
                        : lang === "ta" && item.details.title_ta
                        ? item.details.title_ta
                        : item.details.title;
                    const displaySummary =
                      lang === "hi" && item.details.summary_hi
                        ? item.details.summary_hi
                        : lang === "ta" && item.details.summary_ta
                        ? item.details.summary_ta
                        : item.details.summary;
                    const displayBenefits =
                      lang === "hi" && item.details.financial_benefits_hi
                        ? item.details.financial_benefits_hi
                        : lang === "ta" && item.details.financial_benefits_ta
                        ? item.details.financial_benefits_ta
                        : item.details.financial_benefits;

                    return (
                      <div
                        key={item.scheme_id}
                        className={`bg-white rounded-2xl border p-5 transition-all shadow-xs ${
                          isCentral ? "border-orange-200/80" : "border-slate-200"
                        }`}
                      >
                        <div className="flex flex-wrap items-start justify-between gap-3">
                          <div className="space-y-1">
                            <div className="flex items-center gap-2">
                              <span
                                className={`text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded border ${
                                  isCentral
                                    ? "bg-orange-50 text-orange-800 border-orange-200"
                                    : "bg-teal-50 text-teal-800 border-teal-200"
                                }`}
                              >
                                {isCentral ? t("badge_central") : t("badge_state")}
                              </span>
                              <span className="text-[11px] text-slate-400 flex items-center gap-1">
                                <Calendar className="w-3 h-3" /> Verified: {item.details.last_verified_on}
                              </span>
                            </div>
                            <h3 className="text-base font-bold text-[#0f2b48]">
                              {displayTitle}
                            </h3>
                            {lang !== "en" && <p className="text-xs text-slate-400">{item.details.title}</p>}
                            <p className="text-[11px] text-slate-500">{item.details.department}</p>
                          </div>
                          <div>{getStatusBadge(item.eligibility.status)}</div>
                        </div>

                        <p className="mt-2.5 text-xs text-slate-600 leading-relaxed">
                          {displaySummary}
                        </p>

                        <div className={`mt-3 p-3 rounded-xl flex items-center gap-2.5 border ${
                          isCentral ? "bg-orange-50/70 border-orange-100 text-orange-950" : "bg-teal-50/70 border-teal-100 text-teal-950"
                        }`}>
                          <Sparkles className="w-4 h-4 text-amber-600 shrink-0" />
                          <span className="text-xs font-semibold">{displayBenefits}</span>
                        </div>

                        <div className="mt-3 pt-3 border-t border-slate-100 space-y-1">
                          <p className="text-[11px] font-bold uppercase text-slate-500">Eligibility Evaluation:</p>
                          <p className="text-xs text-slate-700">{item.eligibility.explanation}</p>
                        </div>

                        {isExpanded && (
                          <div className="mt-4 pt-4 border-t border-slate-200 space-y-4 animate-fade-in text-xs">
                            <div>
                              <h4 className="text-xs font-bold text-slate-800 uppercase tracking-wider flex items-center gap-1.5 mb-2">
                                <FileText className="w-3.5 h-3.5 text-teal-600" /> {t("label_required_docs")}
                              </h4>
                              <ul className="grid grid-cols-1 sm:grid-cols-2 gap-1.5 text-xs text-slate-700">
                                {item.details.required_documents.map((doc, di) => (
                                  <li key={di} className="flex items-center gap-2 p-2 rounded-lg bg-slate-50 border border-slate-200">
                                    <span className="w-1.5 h-1.5 rounded-full bg-teal-600"></span>
                                    <span>{doc}</span>
                                  </li>
                                ))}
                              </ul>
                            </div>

                            <div>
                              <h4 className="text-xs font-bold text-slate-800 uppercase tracking-wider flex items-center gap-1.5 mb-2">
                                <Layers className="w-3.5 h-3.5 text-[#0f2b48]" /> Official Application Steps:
                              </h4>
                              <div className="space-y-1.5">
                                {item.application_guide.steps.map((st) => (
                                  <div key={st.step} className="p-2.5 bg-slate-50 rounded-xl border border-slate-200 text-xs">
                                    <div className="flex items-center gap-2 font-semibold text-slate-900">
                                      <span className="w-4 h-4 rounded-full bg-[#0f2b48] text-white flex items-center justify-center text-[10px]">
                                        {st.step}
                                      </span>
                                      <span>{st.title}</span>
                                    </div>
                                    <p className="mt-1 text-slate-600 pl-6">{st.instructions}</p>
                                  </div>
                                ))}
                              </div>
                            </div>

                            <div className="pt-2 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3">
                              <p className="text-[11px] text-slate-500 italic">{item.details.official_notice}</p>
                              <a
                                href={item.details.official_source}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-bold bg-teal-700 hover:bg-teal-800 text-white transition-all shadow-xs shrink-0"
                              >
                                <span>{t("btn_apply_portal")}</span>
                                <ExternalLink className="w-3.5 h-3.5" />
                              </a>
                            </div>
                          </div>
                        )}

                        {/* Bottom Actions Bar */}
                        <div className="mt-4 pt-3 border-t border-slate-100 flex flex-col sm:flex-row items-center justify-between gap-3">
                          <button
                            type="button"
                            onClick={() => setExpandedScheme(isExpanded ? null : item.scheme_id)}
                            className="text-xs font-semibold text-slate-600 hover:text-slate-900 flex items-center gap-1 cursor-pointer order-2 sm:order-1"
                          >
                            <span>{isExpanded ? t("label_less_details") : t("label_requirements")}</span>
                            {isExpanded ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
                          </button>

                          <div className="flex items-center gap-2 w-full sm:w-auto order-1 sm:order-2">
                            <Link
                              href={`/apply?id=${item.scheme_id}`}
                              className="flex-1 sm:flex-none text-center px-3.5 py-2 rounded-xl text-xs font-bold bg-[#0f2b48] hover:bg-[#0b1f35] text-white transition-all shadow-xs"
                            >
                              {t("btn_prepare_app")}
                            </Link>

                            <a
                              href={item.details.official_source}
                              target="_blank"
                              rel="noopener noreferrer"
                              className={`flex-1 sm:flex-none inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl text-xs font-bold text-white transition-all shadow-xs cursor-pointer ${
                                isCentral ? "bg-orange-600 hover:bg-orange-700" : "bg-teal-700 hover:bg-teal-800"
                              }`}
                            >
                              <span>{t("btn_apply_portal")}</span>
                              <ExternalLink className="w-3.5 h-3.5" />
                            </a>
                          </div>
                        </div>
                      </div>
                    );
                  })}
                </div>
              ) : (
                <div className="text-center py-10 text-slate-500 text-xs">
                  No matching verified schemes found for this exact criteria. Try adjusting your query.
                </div>
              )}
            </div>
          )}
        </div>
      </main>

      <Footer />
    </div>
  );
}

export default function DiscoverPage() {
  return (
    <Suspense fallback={<div className="p-10 text-center">Loading AI Scheme Finder...</div>}>
      <DiscoverContent />
    </Suspense>
  );
}
