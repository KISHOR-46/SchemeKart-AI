"use client";

import React, { useState, useEffect, Suspense } from "react";
import { useSearchParams } from "next/navigation";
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
  ExternalLink,
  ShieldCheck,
  CheckCircle2,
  FileText,
  AlertCircle,
  HelpCircle,
  Sparkles,
  ArrowLeft,
  Bot,
  Send,
  User,
  Landmark,
  ArrowRight
} from "lucide-react";
import { API_BASE } from "@/config/api";

interface ChatMessage {
  sender: "bot" | "user";
  text: string;
  suggested_actions?: string[];
}

function ApplyGatewayContent() {
  const { lang, t } = useLanguage();
  const searchParams = useSearchParams();
  const schemeId = searchParams.get("id") || "ind-agri-001";

  // Instant non-null initialization using verified database
  const defaultScheme =
    VERIFIED_SCHEMES_FALLBACK.find((s) => s.id === schemeId) ||
    VERIFIED_SCHEMES_FALLBACK[0];

  const [scheme, setScheme] = useState<Scheme>(defaultScheme);
  const [loading, setLoading] = useState(false);

  // Chatbot State
  const [chatMessages, setChatMessages] = useState<ChatMessage[]>([]);
  const [chatInput, setChatInput] = useState("");
  const [chatLoading, setChatLoading] = useState(false);

  useEffect(() => {
    const matched =
      VERIFIED_SCHEMES_FALLBACK.find((s) => s.id === schemeId) ||
      VERIFIED_SCHEMES_FALLBACK[0];
    setScheme(matched);
    initChat(matched);

    fetch(`${API_BASE}/api/schemes`)
      .then((res) => res.json())
      .then((data) => {
        const found = (data.schemes || []).find((s: Scheme) => s.id === schemeId);
        if (found) {
          setScheme(found);
        }
      })
      .catch(() => {
        // Fallback already in place
      });
  }, [schemeId, lang]);

  const initChat = (s: Scheme) => {
    const schemeDisplayName = getSchemeName(s, lang);
    if (lang === "hi") {
      setChatMessages([
        {
          sender: "bot",
          text: `आपने **${schemeDisplayName}** के लिए **आधिकारिक सरकारी आवेदन गेटवे** चुना है:\n### **${schemeDisplayName}**\n\n🔗 आधिकारिक वेबसाइट: [${s.official_url}](${s.official_url})\n\nआधिकारिक पोर्टल पर जाने से पहले, मैं आपके साथ मुख्य बिंदुओं की पुष्टि कर देता हूँ:\n• दस्तावेज: ${s.required_documents.slice(0, 3).join(", ")}\n• आवेदन माध्यम: ${s.application_mode}\n• शून्य शुल्क: आधिकारिक सरकारी पोर्टलों पर आवेदन 100% निःशुल्क है।\n\nआधिकारिक आवेदन पृष्ठ खोलने के लिए ऊपर **"आधिकारिक सरकारी पोर्टल पर जाएं"** पर क्लिक करें, या मुझसे कोई भी प्रश्न पूछें!`,
          suggested_actions: [
            "पोर्टल पर पंजीकरण के चरण",
            "कौन से दस्तावेज तैयार रखने होंगे?",
            "पात्रता की शर्तें जांचें",
            "क्या कोई आवेदन शुल्क है?",
          ],
        },
      ]);
    } else if (lang === "ta") {
      setChatMessages([
        {
          sender: "bot",
          text: `நீங்கள் **${schemeDisplayName}** திட்டத்திற்கான **அதிகாரப்பூர்வ அரசு விண்ணப்ப வழிகாட்டியை** தேர்ந்தெடுத்துள்ளீர்கள்:\n### **${schemeDisplayName}**\n\n🔗 அதிகாரப்பூர்வ தளம்: [${s.official_url}](${s.official_url})\n\nஅதிகாரப்பூர்வ தளத்திற்கு செல்லும் முன் சரிபார்க்க வேண்டியவை:\n• ஆவணங்கள்: ${s.required_documents.slice(0, 3).join(", ")}\n• விண்ணப்பிக்கும் முறை: ${s.application_mode}\n• இலவசம்: அதிகாரப்பூர்வ அரசு தளங்களில் விண்ணப்பிப்பது 100% இலவசம்.\n\nஅரசு தளத்தை திறக்க மேலே உள்ள **"அதிகாரப்பூர்வ அரசு தளத்திற்கு செல்க"** பொத்தானை கிளிக் செய்யவும், அல்லது ஏதேனும் சந்தேகம் இருந்தால் என்னிடம் கேட்கலாம்!`,
          suggested_actions: [
            "விண்ணப்பிக்கும் முழு வழிமுறை",
            "தேவையான ஆவணங்கள் என்னென்ன?",
            "தகுதி விதிகள் என்ன?",
            "கட்டணம் ஏதும் உண்டா?",
          ],
        },
      ]);
    } else {
      setChatMessages([
        {
          sender: "bot",
          text: `You have selected the **Authorized Government Application Gateway** for:\n### **${schemeDisplayName}**\n\n🔗 Official Website: [${s.official_url}](${s.official_url})\n\nBefore you proceed to the official portal, I am here to verify everything with you:\n• Documents: ${s.required_documents.slice(0, 3).join(", ")}\n• Channel: ${s.application_mode}\n• Zero Fees: Applying on official government portals is 100% free.\n\nClick **"Proceed to Official Government Portal"** above to open the application, or ask me any question!`,
          suggested_actions: [
            "Step-by-step registration on portal",
            "What documents do I need to prepare?",
            "Check eligibility criteria",
            "Is there any application fee?",
          ],
        },
      ]);
    }
  };

  const handleSendChatMessage = async (msg?: string) => {
    const textToSend = msg !== undefined ? msg : chatInput;
    if (!textToSend.trim() || !scheme) return;

    setChatMessages((prev) => [...prev, { sender: "user", text: textToSend }]);
    setChatInput("");
    setChatLoading(true);

    try {
      const response = await fetch(`${API_BASE}/api/schemes/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          scheme_id: scheme.id,
          message: textToSend,
          chat_history: chatMessages.map((m) => ({ sender: m.sender, text: m.text })),
          language: lang,
        }),
      });

      if (!response.ok) throw new Error("API failed");
      const data = await response.json();

      setChatMessages((prev) => [
        ...prev,
        {
          sender: "bot",
          text: data.reply,
          suggested_actions: data.suggested_actions || [],
        },
      ]);
    } catch {
      const schemeDisplayName = getSchemeName(scheme, lang);
      setChatMessages((prev) => [
        ...prev,
        {
          sender: "bot",
          text: `Verified guidance for **${schemeDisplayName}**:\n\n1. Target Portal: [${scheme.official_url}](${scheme.official_url})\n2. Application Mode: ${scheme.application_mode}\n3. Documents Required: ${scheme.required_documents.join(", ")}.\n\nClick the button above to land directly on the authorized government application.`,
          suggested_actions: ["Step-by-step registration", "Required documents"],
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

          if (trimmed.startsWith("### ")) {
            return (
              <div key={idx} className="font-extrabold text-[#0f2b48] text-xs pt-1 border-b border-slate-100 pb-0.5">
                {trimmed.replace("### ", "").replace(/\*\*/g, "")}
              </div>
            );
          }
          if (trimmed.startsWith("#### ")) {
            return (
              <div key={idx} className="font-bold text-slate-800 text-[11px] pt-1">
                {trimmed.replace("#### ", "").replace(/\*\*/g, "")}
              </div>
            );
          }
          if (trimmed.startsWith("• ") || trimmed.startsWith("- ")) {
            return (
              <div key={idx} className="flex items-start gap-1.5 text-xs text-slate-700 pl-1">
                <span className="text-teal-600 font-bold shrink-0 mt-0.5">•</span>
                <span className="flex-1 leading-relaxed">{renderInlineStyles(trimmed.substring(2))}</span>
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

  const isCentral = scheme.jurisdiction === "Central";

  return (
    <div className="min-h-screen flex flex-col bg-[#f8fafc] text-slate-900 font-sans">
      {/* Top Header */}
      <div className="bg-[#0f2b48] text-white px-4 py-3 flex items-center justify-between shadow-md">
        <Link
          href="/schemes"
          className="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 flex items-center gap-1.5 transition-colors cursor-pointer"
        >
          <ArrowLeft className="w-3.5 h-3.5" /> {t("apply_back")}
        </Link>
        <div className="flex items-center gap-2">
          <ShieldCheck className="w-4 h-4 text-emerald-400" />
          <span className="text-xs font-bold font-mono text-emerald-300">{t("apply_badge")}</span>
        </div>
      </div>

      <main className="flex-1 max-w-6xl mx-auto w-full px-4 py-8 md:py-12 flex flex-col lg:flex-row gap-8">
        {/* Left Column: Direct Government Landing Card */}
        <div className="flex-1 space-y-6">
          <div className="bg-white rounded-3xl p-6 sm:p-8 border border-slate-200 shadow-sm space-y-5">
            <div className="flex items-center justify-between">
              <span
                className={`text-[11px] font-bold uppercase tracking-wider px-2.5 py-0.5 rounded border ${
                  isCentral ? "bg-orange-50 text-orange-800 border-orange-200" : "bg-teal-50 text-teal-800 border-teal-200"
                }`}
              >
                {isCentral ? t("badge_central") : t("badge_state")}
              </span>
              <span className="text-xs text-slate-400 font-mono">Last Verified: {scheme.last_verified}</span>
            </div>

            <div>
              <h1 className="text-2xl font-extrabold text-[#0f2b48] leading-tight">
                {getSchemeName(scheme, lang)}
              </h1>
              {lang !== "en" && <p className="text-xs text-slate-400 mt-0.5">{scheme.name}</p>}
              <p className="text-xs text-slate-500 mt-1">{scheme.department}</p>
            </div>

            {/* Direct Official Link Callout Box */}
            <div className="p-4 bg-slate-50 rounded-2xl border border-slate-200 space-y-2">
              <p className="text-[11px] font-bold uppercase tracking-wider text-slate-500">
                {t("apply_card_title")}
              </p>
              <div className="flex items-center gap-2">
                <ShieldCheck className="w-4 h-4 text-emerald-600 shrink-0" />
                <a
                  href={scheme.official_url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-sm font-bold text-teal-700 hover:text-teal-900 underline font-mono break-all"
                >
                  {scheme.official_url}
                </a>
              </div>
              <p className="text-xs text-slate-600 pt-1">
                <strong>{t("label_app_channel")}</strong> {scheme.application_mode}
              </p>
            </div>

            {/* Prominent Action Button: Land on Authorized Govt Application */}
            <a
              href={scheme.official_url}
              target="_blank"
              rel="noopener noreferrer"
              className={`w-full py-4 px-6 rounded-2xl font-bold text-sm text-white shadow-lg flex items-center justify-center gap-2 transition-all transform hover:scale-[1.01] cursor-pointer ${
                isCentral ? "bg-orange-600 hover:bg-orange-700" : "bg-teal-700 hover:bg-teal-800"
              }`}
            >
              <span>{t("apply_btn_proceed")}</span>
              <ExternalLink className="w-4 h-4" />
            </a>

            <div className="p-3 bg-amber-50 rounded-xl border border-amber-200 text-amber-900 text-xs flex items-start gap-2">
              <AlertCircle className="w-4 h-4 text-amber-700 shrink-0 mt-0.5" />
              <span>
                <strong>Official Security Rule:</strong> {t("apply_security_alert")}
              </span>
            </div>

            {/* Benefits */}
            <div className="p-3.5 rounded-2xl bg-teal-50 border border-teal-100 flex items-center gap-2 text-xs font-semibold text-teal-950">
              <Sparkles className="w-4 h-4 text-amber-600 shrink-0" />
              <span>{getSchemeBenefits(scheme, lang)}</span>
            </div>

            {/* Required Documents Checklist */}
            <div className="pt-2 border-t border-slate-100">
              <h3 className="text-xs font-bold uppercase tracking-wider text-slate-700 mb-2.5 flex items-center gap-1.5">
                <FileText className="w-3.5 h-3.5 text-teal-600" /> {t("apply_checklist_title")}
              </h3>
              <ul className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs text-slate-600">
                {scheme.required_documents.map((doc, i) => (
                  <li key={i} className="flex items-center gap-1.5 p-2 rounded-lg bg-slate-50 border border-slate-200">
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600 shrink-0" />
                    <span>{doc}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </div>

        {/* Right Column: Pre-Application AI Assistant */}
        <div className="w-full lg:w-[450px] bg-white rounded-3xl border border-slate-200 shadow-sm flex flex-col h-[600px] overflow-hidden">
          <div className="p-4 bg-slate-50 border-b border-slate-200 flex items-center gap-2.5">
            <div className="w-8 h-8 rounded-xl bg-[#0f2b48] text-white flex items-center justify-center font-bold text-xs">
              <Bot className="w-4 h-4 text-teal-300" />
            </div>
            <div>
              <h3 className="text-xs font-bold text-[#0f2b48]">{t("apply_chat_title")}</h3>
              <p className="text-[10px] text-slate-500">{t("apply_chat_sub")}</p>
            </div>
          </div>

          {/* Messages */}
          <div className="flex-1 p-4 overflow-y-auto space-y-3 bg-slate-50/50 text-xs">
            {chatMessages.map((msg, i) => (
              <div key={i} className="space-y-1.5">
                <div className={`flex gap-2 ${msg.sender === "user" ? "justify-end" : "justify-start"}`}>
                  <div
                    className={`p-3 rounded-2xl max-w-[88%] leading-relaxed ${
                      msg.sender === "user"
                        ? "bg-[#0f2b48] text-white rounded-br-none whitespace-pre-wrap"
                        : "bg-white text-slate-800 rounded-bl-none border border-slate-200 shadow-2xs"
                    }`}
                  >
                    {renderMessageContent(msg.text, msg.sender === "user")}
                  </div>
                </div>

                {/* Suggested Action Chips */}
                {msg.sender === "bot" && msg.suggested_actions && msg.suggested_actions.length > 0 && (
                  <div className="flex flex-wrap gap-1 pl-2">
                    {msg.suggested_actions.map((act, ai) => (
                      <button
                        key={ai}
                        type="button"
                        onClick={() => handleSendChatMessage(act)}
                        className="text-[10.5px] bg-white hover:bg-teal-50 hover:border-teal-300 text-teal-900 border border-slate-200 rounded-full px-2.5 py-1 font-semibold transition-all shadow-2xs cursor-pointer flex items-center gap-1"
                      >
                        <span>{act}</span>
                        <ArrowRight className="w-2.5 h-2.5 text-teal-600" />
                      </button>
                    ))}
                  </div>
                )}
              </div>
            ))}
            {chatLoading && <div className="text-slate-400 italic text-[11px] p-2">Assistant is responding...</div>}
          </div>

          {/* Input */}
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
              placeholder="Ask any question about applying..."
              className="flex-1 text-xs px-3.5 py-2.5 rounded-xl border border-slate-200 focus:outline-hidden focus:border-teal-600 bg-slate-50"
            />
            <button
              type="submit"
              disabled={!chatInput.trim() || chatLoading}
              className="p-2.5 bg-[#0f2b48] text-white rounded-xl text-xs font-bold hover:bg-[#0b1f35] cursor-pointer"
            >
              <Send className="w-3.5 h-3.5" />
            </button>
          </form>
        </div>
      </main>
    </div>
  );
}

export default function ApplyPage() {
  return (
    <Suspense fallback={<div className="p-10 text-center">Opening Official Application Gateway...</div>}>
      <ApplyGatewayContent />
    </Suspense>
  );
}
