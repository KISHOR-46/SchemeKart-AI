"use client";

import React, { useState, useEffect, useRef } from "react";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";
import Link from "next/link";
import { useLanguage } from "@/context/LanguageContext";
import {
  VERIFIED_SCHEMES_FALLBACK,
  Scheme,
  getSchemeName,
  getSchemeDescription,
  getSchemeBenefits,
} from "@/data/schemes";
import {
  Search,
  ExternalLink,
  Calendar,
  Building2,
  GraduationCap,
  Briefcase,
  Users,
  Landmark,
  FileText,
  ChevronDown,
  ChevronUp,
  ArrowRight,
  Sparkles,
  MessageSquare,
  X,
  Send,
  HelpCircle,
  Bot,
  User,
  ShieldCheck,
  CheckCircle2,
  RotateCcw
} from "lucide-react";
import { API_BASE } from "@/config/api";

interface ChatMessage {
  sender: "bot" | "user";
  text: string;
  suggested_actions?: string[];
  official_portal?: string;
}

export default function SchemesPage() {
  const { lang, t } = useLanguage();
  const [schemes, setSchemes] = useState<Scheme[]>(VERIFIED_SCHEMES_FALLBACK as Scheme[]);
  const [searchFilter, setSearchFilter] = useState("");
  const [selectedJurisdiction, setSelectedJurisdiction] = useState<"All" | "Central" | "State">("All");
  const [selectedCategory, setSelectedCategory] = useState<string>("all");
  const [expandedScheme, setExpandedScheme] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [showExtensionModal, setShowExtensionModal] = useState(false);
  const [copiedCode, setCopiedCode] = useState(false);

  // Chatbot State for the Selected Scheme
  const [activeChatScheme, setActiveChatScheme] = useState<Scheme | null>(null);
  const [chatMessages, setChatMessages] = useState<ChatMessage[]>([]);
  const [chatInput, setChatInput] = useState("");
  const [chatLoading, setChatLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    fetch(`${API_BASE}/api/schemes`)
      .then((res) => res.json())
      .then((data) => {
        if (data.schemes && data.schemes.length > 0) {
          setSchemes(data.schemes);
        }
      })
      .catch((err) => {
        console.warn("Backend unavailable, using fallback schemes:", err);
      });
  }, []);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [chatMessages, chatLoading]);

  // Open the Application Guidance Chatbot for a specific scheme
  const openChatForScheme = (scheme: Scheme) => {
    setActiveChatScheme(scheme);
    const schemeDisplayName = getSchemeName(scheme, lang);

    if (lang === "hi") {
      setChatMessages([
        {
          sender: "bot",
          text: `नमस्ते! मैं **${schemeDisplayName}** के लिए आपका समर्पित **एआई आवेदन सहायक** हूँ।\n\nमैं आपकी सहायता कर सकता हूँ:\n• आधिकारिक पोर्टल पर चरण-दर-चरण आवेदन प्रक्रिया समझना\n• अपनी पात्रता एवं आय सीमा की जांच करना\n• आवश्यक दस्तावेजों की चेकलिस्ट तैयार करना\n• आधिकारिक सरकारी पोर्टल पर सुरक्षित रूप से पहुंचना\n\nआप क्या जानना चाहते हैं?`,
          suggested_actions: [
            "चरण-दर-चरण आवेदन कैसे करें?",
            "कौन से दस्तावेज तैयार रखने होंगे?",
            "पात्रता की शर्तें क्या हैं?",
            "क्या कोई आवेदन शुल्क लगता है?",
          ],
          official_portal: scheme.official_url,
        },
      ]);
    } else if (lang === "ta") {
      setChatMessages([
        {
          sender: "bot",
          text: `வணக்கம்! நான் **${schemeDisplayName}** திட்டத்திற்கான உங்கள் பிரத்யேக **விண்ணப்ப வழிகாட்டி**.\n\nநான் உங்களுக்கு உதவக்கூடியவை:\n• அதிகாரப்பூர்வ தளத்தில் விண்ணப்பிக்கும் முழு வழிமுறைகள்\n• உங்கள் தகுதி மற்றும் வருமான வரம்பை சரிபார்த்தல்\n• தேவையான ஆவணங்களின் பட்டியல் தயாரித்தல்\n• அதிகாரப்பூர்வ அரசு தளத்திற்கு பாதுகாப்பாக வழிகாட்டுதல்\n\nஎந்த விவரத்தை முதலில் அறிய விரும்புகிறீர்கள்?`,
          suggested_actions: [
            "விண்ணப்பிக்கும் முழு வழிமுறை என்ன?",
            "தேவையான ஆவணங்கள் என்னென்ன?",
            "தகுதி விதிகள் என்ன?",
            "கட்டணம் ஏதும் செலுத்த வேண்டுமா?",
          ],
          official_portal: scheme.official_url,
        },
      ]);
    } else {
      setChatMessages([
        {
          sender: "bot",
          text: `Hello! I am your dedicated **Scheme Application Assistant** for **${schemeDisplayName}**.\n\nI can help you:\n• Walk through the complete application process step-by-step\n• Verify your eligibility and income thresholds\n• Prepare the required documents checklist\n• Direct you safely to the official government portal\n\nHow would you like to begin?`,
          suggested_actions: [
            "How do I apply step by step?",
            "What documents do I need to prepare?",
            "Check my eligibility criteria",
            "Is there any application fee?",
          ],
          official_portal: scheme.official_url,
        },
      ]);
    }
  };

  const handleSendChatMessage = async (messageText?: string) => {
    const textToSend = messageText !== undefined ? messageText : chatInput;
    if (!textToSend.trim() || !activeChatScheme) return;

    const userMsg: ChatMessage = { sender: "user", text: textToSend };
    setChatMessages((prev) => [...prev, userMsg]);
    setChatInput("");
    setChatLoading(true);

    try {
      const response = await fetch(`${API_BASE}/api/schemes/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          scheme_id: activeChatScheme.id,
          message: textToSend,
          chat_history: chatMessages.map((m) => ({ sender: m.sender, text: m.text })),
          language: lang,
        }),
      });

      if (!response.ok) throw new Error("Chat request failed");
      const data = await response.json();

      setChatMessages((prev) => [
        ...prev,
        {
          sender: "bot",
          text: data.reply,
          suggested_actions: data.suggested_actions || [],
          official_portal: data.official_portal,
        },
      ]);
    } catch (err) {
      console.warn("Chat error:", err);
      setChatMessages((prev) => [
        ...prev,
        {
          sender: "bot",
          text: `Here is the verified guidance for **${activeChatScheme.name}**:\n\n1. Visit the verified portal: [${activeChatScheme.official_url}](${activeChatScheme.official_url})\n2. Application Channel: ${activeChatScheme.application_mode}\n3. Documents Required: ${activeChatScheme.required_documents.join(", ")}.\n\n*Always confirm you are on a verified .gov.in domain.*`,
          suggested_actions: ["Check required documents", "Official website link"],
          official_portal: activeChatScheme.official_url,
        },
      ]);
    } finally {
      setChatLoading(false);
    }
  };

  const renderInlineStyles = (content: string) => {
    const parts = content.split(/(\*\*.*?\*\*|\[.*?\]\(.*?\))/g);
    return parts.map((part, pIdx) => {
      if (part.startsWith("**") && part.endsWith("**")) {
        return <strong key={pIdx} className="font-bold text-[#0f2b48]">{part.slice(2, -2)}</strong>;
      }
      const linkMatch = part.match(/^\[(.*?)\]\((.*?)\)$/);
      if (linkMatch) {
        return (
          <a
            key={pIdx}
            href={linkMatch[2]}
            target="_blank"
            rel="noopener noreferrer"
            className="text-teal-700 underline font-semibold hover:text-teal-900 inline-flex items-center gap-0.5"
          >
            {linkMatch[1]}
          </a>
        );
      }
      return part;
    });
  };

  const renderMessageContent = (text: string, isUser: boolean) => {
    if (isUser) {
      return <div>{text}</div>;
    }

    const lines = text.split("\n");
    return (
      <div className="space-y-1.5">
        {lines.map((line, idx) => {
          const trimmed = line.trim();
          if (!trimmed) return <div key={idx} className="h-1" />;

          // Headers
          if (trimmed.startsWith("### ")) {
            const headingText = trimmed.replace("### ", "").replace(/\*\*/g, "");
            return (
              <div key={idx} className="font-extrabold text-[#0f2b48] text-xs sm:text-sm pt-1 border-b border-slate-100 pb-1">
                {headingText}
              </div>
            );
          }
          if (trimmed.startsWith("#### ")) {
            const subText = trimmed.replace("#### ", "").replace(/\*\*/g, "");
            return (
              <div key={idx} className="font-bold text-slate-800 text-xs pt-1">
                {subText}
              </div>
            );
          }

          // Callout quotes
          if (trimmed.startsWith("> ")) {
            return (
              <div key={idx} className="border-l-3 border-teal-500 bg-teal-50/60 p-2 text-xs text-teal-950 rounded-r-lg my-1 font-medium">
                {renderInlineStyles(trimmed.replace("> ", ""))}
              </div>
            );
          }

          // Bullet points
          if (trimmed.startsWith("• ") || trimmed.startsWith("- ") || trimmed.startsWith("* ")) {
            const bulletText = trimmed.substring(2);
            return (
              <div key={idx} className="flex items-start gap-1.5 text-xs text-slate-700 pl-1">
                <span className="text-teal-600 font-bold shrink-0 mt-0.5">•</span>
                <span className="flex-1 leading-relaxed">{renderInlineStyles(bulletText)}</span>
              </div>
            );
          }

          // Numbered list: e.g. 1. or 2.
          const numMatch = trimmed.match(/^(\d+)\.\s+(.*)/);
          if (numMatch) {
            return (
              <div key={idx} className="flex items-start gap-1.5 text-xs text-slate-700 pl-1">
                <span className="font-bold text-[#0f2b48] shrink-0 text-[11px]">{numMatch[1]}.</span>
                <span className="flex-1 leading-relaxed">{renderInlineStyles(numMatch[2])}</span>
              </div>
            );
          }

          return (
            <div key={idx} className="text-xs text-slate-700 leading-relaxed">
              {renderInlineStyles(line)}
            </div>
          );
        })}
      </div>
    );
  };

  const filteredSchemes = schemes.filter((s) => {
    if (selectedJurisdiction !== "All" && s.jurisdiction !== selectedJurisdiction) return false;
    if (selectedCategory !== "all" && s.category !== selectedCategory) return false;
    if (searchFilter.trim()) {
      const q = searchFilter.toLowerCase();
      const inName =
        s.name.toLowerCase().includes(q) ||
        (s.name_ta && s.name_ta.includes(q)) ||
        (s.name_hi && s.name_hi.includes(q));
      const inDesc =
        s.description.toLowerCase().includes(q) ||
        (s.description_ta && s.description_ta.includes(q)) ||
        (s.description_hi && s.description_hi.includes(q));
      const inDept = s.department.toLowerCase().includes(q);
      const inBenefits =
        s.benefits.toLowerCase().includes(q) ||
        (s.benefits_ta && s.benefits_ta.includes(q)) ||
        (s.benefits_hi && s.benefits_hi.includes(q));
      if (!inName && !inDesc && !inDept && !inBenefits) return false;
    }
    return true;
  });

  return (
    <div className="min-h-screen flex flex-col bg-[#f8fafc] text-slate-900 font-sans relative w-full overflow-x-hidden">
      <Navbar />

      <main className="flex-1 py-10 md:py-14">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          {/* Header */}
          <div className="text-center max-w-3xl mx-auto mb-10">
            <span className="text-xs font-bold uppercase tracking-wider text-teal-700">
              {t("dir_badge")}
            </span>
            <h1 className="text-2xl sm:text-4xl font-extrabold text-[#0f2b48] mt-1">
              {t("dir_title")}
            </h1>
            <p className="mt-2 text-xs sm:text-sm text-slate-600">
              {t("dir_subtitle")}
            </p>
          </div>

          {/* Extension Notification Banner */}
          <div className="mb-6 bg-gradient-to-r from-[#0f2b48] via-[#0f3a5f] to-[#0d9488] rounded-2xl p-4 sm:p-5 text-white shadow-md flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 border border-teal-500/30">
            <div className="flex items-center gap-3.5">
              <div className="w-10 h-10 rounded-xl bg-teal-500/20 border border-teal-400/40 flex items-center justify-center shrink-0">
                <Bot className="w-5 h-5 text-teal-300" />
              </div>
              <div>
                <div className="flex items-center gap-2">
                  <h3 className="text-sm sm:text-base font-bold">{t("ext_banner_title")}</h3>
                  <span className="bg-emerald-400/20 text-emerald-300 text-[10px] font-extrabold px-2 py-0.5 rounded-full border border-emerald-400/30 uppercase tracking-wide">
                    {t("ext_banner_badge")}
                  </span>
                </div>
                <p className="text-xs text-slate-200 mt-0.5">
                  {t("ext_banner_desc")}
                </p>
              </div>
            </div>
            <button
              type="button"
              onClick={() => setShowExtensionModal(true)}
              className="px-4 py-2.5 bg-teal-500 hover:bg-teal-400 text-[#0f2b48] font-bold text-xs rounded-xl shadow-xs transition-all whitespace-nowrap cursor-pointer shrink-0"
            >
              {t("ext_banner_btn")}
            </button>
          </div>

          {/* Search & Filter Bar */}
          <div className="bg-white rounded-2xl border border-slate-200 p-4 shadow-xs mb-8 space-y-4">
            <div className="flex flex-col sm:flex-row gap-3 items-center justify-between">
              {/* Text Search */}
              <div className="relative w-full sm:w-96">
                <Search className="w-4 h-4 text-slate-400 absolute left-3 top-3" />
                <input
                  type="text"
                  value={searchFilter}
                  onChange={(e) => setSearchFilter(e.target.value)}
                  placeholder={t("search_placeholder")}
                  className="w-full pl-9 pr-4 py-2 text-xs rounded-xl border border-slate-200 focus:outline-hidden focus:border-teal-500"
                />
              </div>

              {/* Jurisdiction Scope Tabs */}
              <div className="grid grid-cols-3 sm:flex items-center gap-1 sm:gap-1.5 bg-slate-100 p-1 rounded-xl text-[11px] sm:text-xs font-semibold w-full sm:w-auto text-center">
                <button
                  type="button"
                  onClick={() => setSelectedJurisdiction("All")}
                  className={`px-1.5 sm:px-3 py-1.5 rounded-lg transition-all truncate ${
                    selectedJurisdiction === "All" ? "bg-white text-[#0f2b48] shadow-xs font-bold" : "text-slate-600 hover:text-slate-900"
                  }`}
                >
                  {t("all_schemes_count")} ({schemes.length})
                </button>
                <button
                  type="button"
                  onClick={() => setSelectedJurisdiction("Central")}
                  className={`px-1.5 sm:px-3 py-1.5 rounded-lg transition-all truncate ${
                    selectedJurisdiction === "Central" ? "bg-white text-orange-800 shadow-xs font-bold" : "text-slate-600 hover:text-slate-900"
                  }`}
                >
                  {t("central_schemes_count")} ({schemes.filter((s) => s.jurisdiction === "Central").length})
                </button>
                <button
                  type="button"
                  onClick={() => setSelectedJurisdiction("State")}
                  className={`px-1.5 sm:px-3 py-1.5 rounded-lg transition-all truncate ${
                    selectedJurisdiction === "State" ? "bg-white text-teal-800 shadow-xs font-bold" : "text-slate-600 hover:text-slate-900"
                  }`}
                >
                  {t("state_schemes_count")} ({schemes.filter((s) => s.jurisdiction === "State").length})
                </button>
              </div>
            </div>

            {/* Category Filter Chips */}
            <div className="flex flex-wrap gap-2 pt-2 border-t border-slate-100 text-xs">
              {[
                { id: "all", label: t("cat_all") },
                { id: "agriculture", label: t("cat_agriculture") },
                { id: "business", label: t("cat_business") },
                { id: "education", label: t("cat_education") },
                { id: "healthcare", label: t("cat_healthcare") },
                { id: "family_welfare", label: t("cat_family") },
                { id: "housing", label: t("cat_housing") },
              ].map((cat) => (
                <button
                  key={cat.id}
                  type="button"
                  onClick={() => setSelectedCategory(cat.id)}
                  className={`px-3 py-1 rounded-full border transition-all ${
                    selectedCategory === cat.id
                      ? "bg-[#0f2b48] text-white border-[#0f2b48]"
                      : "bg-slate-50 text-slate-600 border-slate-200 hover:bg-slate-100"
                  }`}
                >
                  {cat.label}
                </button>
              ))}
            </div>
          </div>

          {/* Schemes Directory Grid */}
          {loading ? (
            <div className="text-center py-16 text-slate-400">Loading scheme directory...</div>
          ) : filteredSchemes.length === 0 ? (
            <div className="text-center py-16 text-slate-500 bg-white rounded-2xl border border-slate-200">
              No government schemes match the selected filters.
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {filteredSchemes.map((scheme) => {
                const isExpanded = expandedScheme === scheme.id;
                const isCentral = scheme.jurisdiction === "Central";
                const schemeName = getSchemeName(scheme, lang);
                const schemeDesc = getSchemeDescription(scheme, lang);
                const schemeBen = getSchemeBenefits(scheme, lang);

                return (
                  <div
                    key={scheme.id}
                    className={`bg-white rounded-2xl border transition-all p-5 shadow-xs flex flex-col justify-between ${
                      isCentral ? "hover:border-orange-400" : "hover:border-teal-400"
                    }`}
                  >
                    <div>
                      {/* Badge Row */}
                      <div className="flex items-center justify-between mb-3">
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
                          <Calendar className="w-3 h-3" /> {scheme.last_verified}
                        </span>
                      </div>

                      <h3 className="text-base font-bold text-[#0f2b48] leading-snug">
                        {schemeName}
                      </h3>
                      {lang !== "en" && <p className="text-xs text-slate-400 mt-0.5">{scheme.name}</p>}
                      <p className="text-[11px] text-slate-500 mt-1">{scheme.department}</p>

                      <p className="mt-3 text-xs text-slate-600 leading-relaxed">
                        {schemeDesc}
                      </p>

                      {/* Benefit Pill */}
                      <div
                        className={`mt-3 p-2.5 rounded-xl text-xs font-semibold flex items-center gap-2 border ${
                          isCentral
                            ? "bg-orange-50 text-orange-950 border-orange-100"
                            : "bg-teal-50 text-teal-950 border-teal-100"
                        }`}
                      >
                        <Sparkles className="w-3.5 h-3.5 text-amber-600 shrink-0" />
                        <span>{schemeBen}</span>
                      </div>

                      {/* Expandable Documents */}
                      {isExpanded && (
                        <div className="mt-4 pt-4 border-t border-slate-100 space-y-3 animate-fade-in text-xs">
                          <div>
                            <h4 className="font-bold text-slate-800 uppercase text-[10px] tracking-wider mb-1.5 flex items-center gap-1">
                              <FileText className="w-3.5 h-3.5 text-teal-600" /> {t("label_required_docs")}
                            </h4>
                            <ul className="space-y-1 text-slate-600">
                              {scheme.required_documents.map((doc, di) => (
                                <li key={di} className="flex items-center gap-1.5">
                                  <span className="w-1.5 h-1.5 rounded-full bg-teal-600"></span>
                                  <span>{doc}</span>
                                </li>
                              ))}
                            </ul>
                          </div>

                          <div className="pt-2">
                            <p className="text-[10px] text-slate-400 uppercase font-bold">{t("label_app_channel")}</p>
                            <p className="text-slate-600 mt-0.5">{scheme.application_mode}</p>
                          </div>
                        </div>
                      )}
                    </div>

                    {/* Bottom Actions: Direct Government Portal Application & AI Guidance */}
                    <div className="mt-5 pt-3 border-t border-slate-100 flex flex-col gap-2.5">
                      <div className="flex items-center justify-between">
                        <button
                          type="button"
                          onClick={() => setExpandedScheme(isExpanded ? null : scheme.id)}
                          className="text-xs font-semibold text-slate-600 hover:text-slate-900 inline-flex items-center gap-1"
                        >
                          <span>{isExpanded ? t("label_less_details") : t("label_requirements")}</span>
                          {isExpanded ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
                        </button>

                        <span className="text-[11px] font-mono text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">
                          {scheme.official_url.replace("https://", "").replace("/", "")}
                        </span>
                      </div>

                      {/* Direct Authorized Government Portal Button + Pre-Application Guidance Chatbot */}
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                        {/* 1. DIRECT AUTHORIZED GOVERNMENT APPLICATION PORTAL */}
                        <a
                          href={scheme.official_url}
                          target="_blank"
                          rel="noopener noreferrer"
                          className={`py-2.5 px-3 rounded-xl text-xs font-bold transition-all shadow-xs flex items-center justify-center gap-1.5 cursor-pointer ${
                            isCentral
                              ? "bg-orange-600 hover:bg-orange-700 text-white"
                              : "bg-teal-700 hover:bg-teal-800 text-white"
                          }`}
                        >
                          <span>{t("btn_apply_portal")}</span>
                          <ExternalLink className="w-3.5 h-3.5" />
                        </a>

                        {/* 2. In-Page Guidance Chatbot */}
                        <button
                          type="button"
                          onClick={() => openChatForScheme(scheme)}
                          className="py-2.5 px-3 rounded-xl text-xs font-bold bg-[#0f2b48] hover:bg-[#0b1f35] text-white transition-all shadow-xs flex items-center justify-center gap-1.5 cursor-pointer"
                        >
                          <MessageSquare className="w-3.5 h-3.5" />
                          <span>{t("btn_ai_guide")}</span>
                        </button>
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      </main>

      {/* ========================================================================= */}
      {/* SCHEME APPLICATION ASSISTANT CHATBOT DRAWER                                */}
      {/* ========================================================================= */}
      {activeChatScheme && (
        <div className="fixed inset-0 z-50 overflow-hidden bg-slate-950/60 backdrop-blur-xs flex justify-end animate-fade-in">
          <div className="bg-white w-full max-w-lg h-full shadow-2xl flex flex-col border-l border-slate-200">
            {/* Chatbot Header */}
            <div className="p-4 border-b border-slate-200 bg-slate-50 flex items-center justify-between">
              <div className="flex items-center gap-3">
                <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-[#0f2b48] to-[#0d9488] text-white flex items-center justify-center shadow-xs">
                  <Bot className="w-5 h-5 text-teal-200" />
                </div>
                <div>
                  <div className="flex items-center gap-1.5">
                    <h3 className="text-sm font-bold text-[#0f2b48]">Application Assistant</h3>
                    <span className="text-[10px] font-bold px-1.5 py-0.2 rounded bg-emerald-100 text-emerald-800">
                      Live
                    </span>
                  </div>
                  <p className="text-[11px] text-slate-500 font-medium truncate max-w-[240px]">
                    {activeChatScheme.name}
                  </p>
                </div>
              </div>

              <button
                type="button"
                onClick={() => setActiveChatScheme(null)}
                className="p-2 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-200 transition-colors"
                aria-label="Close assistant"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            {/* Verification & Trust Ribbon */}
            <div className="px-4 py-2 bg-teal-50/90 border-b border-teal-100 flex items-center justify-between text-[11px] text-teal-900 font-medium">
              <span className="flex items-center gap-1">
                <ShieldCheck className="w-3.5 h-3.5 text-teal-700" />
                <span>Verified Department Guide</span>
              </span>
              <a
                href={activeChatScheme.official_url}
                target="_blank"
                rel="noopener noreferrer"
                className="text-teal-800 hover:text-teal-950 underline flex items-center gap-1 font-bold"
              >
                Official Portal <ExternalLink className="w-3 h-3" />
              </a>
            </div>

            {/* Chat Messages Body */}
            <div className="flex-1 p-4 overflow-y-auto space-y-4 bg-slate-50/50">
              {chatMessages.map((msg, idx) => (
                <div
                  key={idx}
                  className={`flex gap-2.5 ${msg.sender === "user" ? "justify-end" : "justify-start"}`}
                >
                  {msg.sender === "bot" && (
                    <div className="w-7 h-7 rounded-lg bg-[#0f2b48] text-white flex items-center justify-center text-xs shrink-0 mt-0.5">
                      <Bot className="w-4 h-4 text-teal-300" />
                    </div>
                  )}

                  <div className={`max-w-[85%] space-y-2`}>
                    <div
                      className={`p-3.5 rounded-2xl text-xs sm:text-sm leading-relaxed ${
                        msg.sender === "user"
                          ? "bg-[#0f2b48] text-white rounded-br-none shadow-xs whitespace-pre-wrap"
                          : "bg-white text-slate-800 rounded-bl-none border border-slate-200/90 shadow-2xs"
                      }`}
                    >
                      {renderMessageContent(msg.text, msg.sender === "user")}
                    </div>

                    {/* Suggested Follow-up Actions if bot sent them */}
                    {msg.sender === "bot" && msg.suggested_actions && msg.suggested_actions.length > 0 && (
                      <div className="flex flex-wrap gap-1.5 pt-1">
                        {msg.suggested_actions.map((act, ai) => (
                          <button
                            key={ai}
                            type="button"
                            onClick={() => handleSendChatMessage(act)}
                            className="text-[11px] bg-white hover:bg-teal-50 hover:border-teal-300 text-teal-900 border border-slate-200 rounded-full px-2.5 py-1 font-semibold transition-all shadow-2xs cursor-pointer flex items-center gap-1"
                          >
                            <span>{act}</span>
                            <ArrowRight className="w-2.5 h-2.5 text-teal-600" />
                          </button>
                        ))}
                      </div>
                    )}
                  </div>

                  {msg.sender === "user" && (
                    <div className="w-7 h-7 rounded-lg bg-teal-600 text-white flex items-center justify-center text-xs shrink-0 mt-0.5">
                      <User className="w-4 h-4" />
                    </div>
                  )}
                </div>
              ))}

              {chatLoading && (
                <div className="flex gap-2.5 items-center text-xs text-slate-500 italic p-2">
                  <div className="w-2 h-2 rounded-full bg-teal-600 animate-ping"></div>
                  <span>Assistant is preparing step-by-step guidance...</span>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>

            {/* Quick Action Chips Above Input */}
            <div className="p-2 border-t border-slate-200/80 bg-white flex items-center gap-1.5 overflow-x-auto text-[11px]">
              <span className="text-slate-400 font-bold px-1 text-[10px] uppercase">Ask:</span>
              <button
                type="button"
                onClick={() => handleSendChatMessage("What are the exact application steps?")}
                className="bg-slate-100 hover:bg-slate-200 px-2.5 py-1 rounded-lg text-slate-700 shrink-0 font-medium"
              >
                Application Steps
              </button>
              <button
                type="button"
                onClick={() => handleSendChatMessage("What documents do I need?")}
                className="bg-slate-100 hover:bg-slate-200 px-2.5 py-1 rounded-lg text-slate-700 shrink-0 font-medium"
              >
                Documents
              </button>
              <button
                type="button"
                onClick={() => handleSendChatMessage("Am I eligible?")}
                className="bg-slate-100 hover:bg-slate-200 px-2.5 py-1 rounded-lg text-slate-700 shrink-0 font-medium"
              >
                Eligibility
              </button>
              <button
                type="button"
                onClick={() => handleSendChatMessage("Is there any fee?")}
                className="bg-slate-100 hover:bg-slate-200 px-2.5 py-1 rounded-lg text-slate-700 shrink-0 font-medium"
              >
                Fees
              </button>
            </div>

            {/* Chatbot Input Box */}
            <form
              onSubmit={(e) => {
                e.preventDefault();
                handleSendChatMessage();
              }}
              className="p-3 border-t border-slate-200 bg-white flex items-center gap-2"
            >
              <input
                type="text"
                value={chatInput}
                onChange={(e) => setChatInput(e.target.value)}
                placeholder={`Ask any question about applying for ${activeChatScheme.name.split(" ")[0]}...`}
                className="flex-1 text-xs sm:text-sm px-3.5 py-2.5 rounded-xl border border-slate-200 focus:outline-hidden focus:border-teal-600 bg-slate-50"
              />
              <button
                type="submit"
                disabled={!chatInput.trim() || chatLoading}
                className={`p-2.5 rounded-xl font-bold transition-all ${
                  !chatInput.trim() || chatLoading
                    ? "bg-slate-200 text-slate-400 cursor-not-allowed"
                    : "bg-[#0f2b48] hover:bg-[#0b1f35] text-white shadow-xs cursor-pointer"
                }`}
                aria-label="Send message"
              >
                <Send className="w-4 h-4" />
              </button>
            </form>
          </div>
        </div>
      )}

      {/* Chrome Extension Setup Modal for Official Portals */}
      {showExtensionModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-xs animate-fade-in">
          <div className="bg-white rounded-3xl max-w-xl w-full p-6 shadow-2xl border border-slate-200 relative overflow-hidden">
            {/* Top Accent Bar */}
            <div className="absolute top-0 left-0 right-0 h-2 bg-gradient-to-r from-[#0f2b48] via-teal-500 to-emerald-400"></div>

            <div className="flex items-start justify-between mt-2">
              <div className="flex items-center gap-3">
                <div className="w-12 h-12 rounded-2xl bg-teal-50 border border-teal-200 flex items-center justify-center text-teal-800">
                  <Bot className="w-6 h-6" />
                </div>
                <div>
                  <h3 className="text-lg font-extrabold text-[#0f2b48]">
                    {t("ext_modal_title")}
                  </h3>
                  <p className="text-xs text-slate-500">
                    {t("ext_modal_sub")}
                  </p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setShowExtensionModal(false)}
                className="p-1 rounded-xl text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-all cursor-pointer"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            {/* Instruction Steps */}
            <div className="mt-5 space-y-3.5">
              <div className="bg-slate-50 p-3.5 rounded-2xl border border-slate-200">
                <div className="flex items-center gap-2.5 font-bold text-xs text-[#0f2b48]">
                  <span className="w-6 h-6 rounded-full bg-[#0f2b48] text-white flex items-center justify-center text-[11px]">1</span>
                  <span>{t("ext_step1_title")}</span>
                </div>
                <p className="text-xs text-slate-600 mt-1 pl-8">
                  {t("ext_step1_desc")}
                </p>
              </div>

              <div className="bg-slate-50 p-3.5 rounded-2xl border border-slate-200">
                <div className="flex items-center gap-2.5 font-bold text-xs text-[#0f2b48]">
                  <span className="w-6 h-6 rounded-full bg-[#0f2b48] text-white flex items-center justify-center text-[11px]">2</span>
                  <span>{t("ext_step2_title")}</span>
                </div>
                <p className="text-xs text-slate-600 mt-1 pl-8">
                  {t("ext_step2_desc")}
                </p>
              </div>

              <div className="bg-slate-50 p-3.5 rounded-2xl border border-slate-200">
                <div className="flex items-center gap-2.5 font-bold text-xs text-[#0f2b48]">
                  <span className="w-6 h-6 rounded-full bg-[#0f2b48] text-white flex items-center justify-center text-[11px]">3</span>
                  <span>{t("ext_step3_title")}</span>
                </div>
                <p className="text-xs text-slate-600 mt-1 pl-8">
                  {t("ext_step3_desc")}
                </p>
                <div className="mt-2 pl-8 flex items-center gap-2">
                  <input
                    type="text"
                    readOnly
                    value="c:\Users\Kishor S\OneDrive\Desktop\SCHEMEAGENT\extension"
                    className="flex-1 bg-white border border-slate-200 rounded-lg px-2.5 py-1 text-[11px] font-mono text-slate-700"
                  />
                  <button
                    type="button"
                    onClick={() => {
                      navigator.clipboard.writeText("c:\\Users\\Kishor S\\OneDrive\\Desktop\\SCHEMEAGENT\\extension");
                      setCopiedCode(true);
                      setTimeout(() => setCopiedCode(false), 2000);
                    }}
                    className="px-3 py-1 bg-[#0f2b48] text-white text-[11px] font-bold rounded-lg cursor-pointer hover:bg-slate-800"
                  >
                    {copiedCode ? t("btn_copied") : t("btn_copy_path")}
                  </button>
                </div>
              </div>
            </div>

            {/* Test Action */}
            <div className="mt-5 pt-4 border-t border-slate-100 flex items-center justify-between">
              <span className="text-[11px] text-emerald-700 font-semibold flex items-center gap-1">
                <CheckCircle2 className="w-4 h-4 text-emerald-600" />
                Matches pmkisan.gov.in & all .gov.in portals
              </span>
              <a
                href="https://pmkisan.gov.in"
                target="_blank"
                rel="noopener noreferrer"
                className="px-4 py-2 bg-gradient-to-r from-orange-600 to-amber-600 hover:from-orange-700 hover:to-amber-700 text-white font-bold text-xs rounded-xl shadow-xs flex items-center gap-1.5 cursor-pointer"
              >
                <span>{t("btn_launch_pmkisan")}</span>
                <ExternalLink className="w-3.5 h-3.5" />
              </a>
            </div>
          </div>
        </div>
      )}

      <Footer />
    </div>
  );
}
