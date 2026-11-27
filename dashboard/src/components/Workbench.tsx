import React from 'react';
import { Lock, RefreshCw, Copy, CheckCircle2, Terminal, Check } from 'lucide-react';
import { TaskResponse } from '../types';

interface WorkbenchProps {
  activeUrl: string;
  isRunning: boolean;
  lastResponse: TaskResponse | null;
  logs: string[];
}

export const Workbench: React.FC<WorkbenchProps> = ({
  activeUrl,
  isRunning,
  lastResponse,
  logs,
}) => {
  const [copied, setCopied] = React.useState(false);

  const jsonPayload = lastResponse
    ? JSON.stringify(
        {
          task: lastResponse.task,
          target_url: lastResponse.target_url,
          page_title: lastResponse.page_title,
          elapsed_ms: lastResponse.elapsed_ms,
          duration_seconds: lastResponse.duration_seconds,
          video_artifact: lastResponse.video_path,
        },
        null,
        2
      )
    : JSON.stringify(
        {
          source: 'news.ycombinator.com',
          proxy_country: 'US',
          status: 200,
          video_recording: true,
          schema_match: '100%',
          items_extracted: 30,
        },
        null,
        2
      );

  const handleCopy = () => {
    navigator.clipboard.writeText(jsonPayload);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <section className="w-full" id="workbench">
      <div className="w-full rounded-2xl bg-white border border-[#EAE4D9] shadow-xl overflow-hidden flex flex-col">
        {/* macOS Window Chrome Header */}
        <div className="h-11 bg-[#F0E9DC] px-4 flex items-center justify-between select-none border-b border-[#EAE4D9]">
          <div className="flex items-center gap-2">
            <div className="w-3 h-3 rounded-full bg-[#FF5F56] shadow-inner" />
            <div className="w-3 h-3 rounded-full bg-[#FFBD2E] shadow-inner" />
            <div className="w-3 h-3 rounded-full bg-[#27C93F] shadow-inner" />
            <span className="ml-3 hidden sm:inline-block font-mono text-[11px] text-[#605C55]">
              session_id: ws_01jk98b
            </span>
          </div>

          <div className="flex items-center justify-center flex-1 max-w-md mx-3">
            <div className="w-full h-7 px-3 rounded-md bg-white border border-[#EAE4D9] flex items-center justify-between text-xs font-mono text-[#1A1A18] shadow-sm">
              <div className="flex items-center gap-1.5 truncate">
                <Lock className="w-3.5 h-3.5 text-emerald-600 shrink-0" />
                <span className="truncate">{activeUrl}</span>
              </div>
              <RefreshCw className="w-3 h-3 text-[#605C55] shrink-0 hover:rotate-180 transition-transform cursor-pointer" />
            </div>
          </div>

          <div className="flex items-center gap-2">
            <div
              className={`flex items-center gap-1 px-2.5 py-0.5 rounded-full font-mono text-[10px] font-bold ${
                isRunning
                  ? 'bg-red-100 text-red-700 animate-pulse'
                  : 'bg-emerald-100 text-emerald-700'
              }`}
            >
              <span
                className={`w-1.5 h-1.5 rounded-full ${
                  isRunning ? 'bg-red-600' : 'bg-emerald-600'
                }`}
              />
              <span>{isRunning ? 'RUNNING' : 'REC 00:38'}</span>
            </div>
            <span className="hidden md:inline font-mono text-[11px] text-[#605C55]">
              1280x800 @60fps
            </span>
          </div>
        </div>

        {/* 3-Column Workbench Body */}
        <div className="grid grid-cols-1 lg:grid-cols-12 min-h-[500px]">
          {/* Left Column: Steps & Terminal (3 cols) */}
          <div className="lg:col-span-3 bg-[#F7F2E9] p-4 border-r border-[#EAE4D9] flex flex-col justify-between">
            <div className="flex flex-col gap-3">
              <div className="flex items-center justify-between pb-1">
                <span className="font-headline font-bold text-xs text-[#1A1A18]">
                  Execution Pipeline
                </span>
                <span className="font-mono text-[10px] px-2 py-0.5 rounded-full bg-[#E0D8C9] border border-[#EAE4D9] text-[#605C55]">
                  Step 4/5
                </span>
              </div>

              {/* Steps List */}
              <div className="flex flex-col gap-2 text-xs">
                <div className="flex items-start gap-2.5 p-2 rounded-lg bg-white border border-[#EAE4D9] shadow-subtle">
                  <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
                  <div className="flex flex-col">
                    <span className="font-semibold text-[#1A1A18]">
                      1. Residential Proxy
                    </span>
                    <span className="text-[10px] text-[#605C55] font-mono">
                      US-East-1 • 24ms handshake
                    </span>
                  </div>
                </div>

                <div className="flex items-start gap-2.5 p-2 rounded-lg bg-white border border-[#EAE4D9] shadow-subtle">
                  <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
                  <div className="flex flex-col">
                    <span className="font-semibold text-[#1A1A18]">
                      2. Context & Navigation
                    </span>
                    <span className="text-[10px] text-[#605C55] font-mono">
                      HTTP 200 • DOM 410ms
                    </span>
                  </div>
                </div>

                <div className="flex items-start gap-2.5 p-2.5 rounded-lg bg-[#FFE8DC] border border-[#FF5C00]/30 shadow-subtle relative overflow-hidden">
                  <div className="absolute left-0 top-0 bottom-0 w-1 bg-[#FF5C00]" />
                  <span className="text-[#FF5C00] font-bold text-xs mt-0.5 animate-spin">
                    ⚙
                  </span>
                  <div className="flex flex-col pl-1">
                    <span className="font-bold text-[#370E00]">
                      3. DOM Element Interaction
                    </span>
                    <span className="text-[10px] text-[#FF5C00] font-mono font-semibold">
                      Clicking #pricing-tier-pro
                    </span>
                  </div>
                </div>

                <div className="flex items-start gap-2.5 p-2 rounded-lg bg-[#F0E9DC] border border-[#EAE4D9] text-[#605C55]">
                  <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
                  <div className="flex flex-col">
                    <span className="font-medium">4. Extract Product Schema</span>
                    <span className="text-[10px] text-[#605C55] font-mono">
                      30 Articles Parsed
                    </span>
                  </div>
                </div>

                <div className="flex items-start gap-2.5 p-2 rounded-lg bg-[#F0E9DC] border border-[#EAE4D9] text-[#605C55]">
                  <span className="text-xs text-[#FF5C00]">🎥</span>
                  <div className="flex flex-col">
                    <span className="font-medium">5. Video Proof Packaging</span>
                    <span className="text-[10px] text-[#605C55] font-mono">
                      Lossless H.264 stream
                    </span>
                  </div>
                </div>
              </div>
            </div>

            {/* Terminal Stdout Snippet */}
            <div className="mt-4 p-2.5 rounded-xl bg-[#121212] text-[#F4F0E9] font-mono text-[10px] flex flex-col gap-1 shadow-inner">
              <div className="flex items-center justify-between text-gray-400 pb-1 border-b border-gray-800">
                <span className="flex items-center gap-1">
                  <Terminal className="w-3 h-3 text-emerald-400" />
                  <span>cdp_agent_stdout</span>
                </span>
                <span className="text-emerald-400">live</span>
              </div>
              <div className="text-gray-300 space-y-0.5 max-h-24 overflow-y-auto">
                {logs.length > 0 ? (
                  logs.map((log, i) => (
                    <div key={i} className="truncate">
                      {log}
                    </div>
                  ))
                ) : (
                  <>
                    <div className="text-gray-500">[14:02:08] Proxy handshake verified: US-East-1</div>
                    <div className="text-gray-400">[14:02:10] CDP element located `div.pricing-grid`</div>
                    <div className="text-[#FFBA20] font-semibold">[14:02:11] Selector matched in 18ms. Click simulated.</div>
                  </>
                )}
              </div>
            </div>
          </div>

          {/* Center Column: Live Viewport Canvas (6 cols) */}
          <div className="lg:col-span-6 bg-white p-5 flex flex-col justify-between border-r border-[#EAE4D9]">
            <div className="flex items-center justify-between pb-3 border-b border-[#EAE4D9] text-xs">
              <div className="flex items-center gap-2">
                <div className="w-5 h-5 rounded bg-[#121212] flex items-center justify-center text-white text-[10px] font-bold">
                  C
                </div>
                <span className="font-headline font-bold text-[#1A1A18]">
                  CloudSync Enterprise Pricing
                </span>
              </div>
              <span className="font-mono text-[10px] text-[#FF5C00] bg-[#FFE8DC] px-2.5 py-0.5 rounded-full font-bold">
                Live DOM Overlay
              </span>
            </div>

            {/* Target Page Simulation with Agent Cursor */}
            <div className="flex-1 flex flex-col justify-center items-center py-4 relative">
              <div className="text-center mb-4">
                <span className="font-mono text-[10px] text-[#FF5C00] uppercase font-bold tracking-wider">
                  Transparent Plans
                </span>
                <h3 className="font-headline text-lg font-bold text-[#1A1A18] mt-0.5">
                  Scale your distributed sync
                </h3>
              </div>

              {/* 3 Pricing Cards Simulation */}
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 w-full">
                {/* Starter */}
                <div className="p-3 rounded-xl bg-[#F7F2E9] border border-[#EAE4D9] flex flex-col justify-between">
                  <div>
                    <span className="text-xs font-semibold text-[#605C55]">Starter</span>
                    <div className="mt-1 flex items-baseline gap-0.5">
                      <span className="font-headline text-base font-bold text-[#1A1A18]">$19</span>
                      <span className="font-mono text-[10px] text-[#605C55]">/mo</span>
                    </div>
                    <div className="mt-2 text-[10px] text-[#605C55] space-y-1">
                      <div>✓ 3 Team Seats</div>
                      <div>✓ 50GB Sync</div>
                    </div>
                  </div>
                  <button className="mt-3 w-full py-1 rounded bg-[#E0D8C9] text-[#1A1A18] text-[10px] font-semibold">
                    Select
                  </button>
                </div>

                {/* Pro Tier (Agent Highlighted) */}
                <div className="p-3 rounded-xl bg-white border-2 border-[#FF5C00] shadow-md flex flex-col justify-between relative ring-2 ring-[#FF5C00]/20">
                  <div className="absolute -top-3 left-2 px-2 py-0.5 rounded-full bg-[#FF5C00] text-white font-mono text-[9px] font-bold shadow-sm">
                    [cursor: ai-agent-01] clicking
                  </div>
                  <div>
                    <div className="flex items-center justify-between">
                      <span className="text-xs font-bold text-[#FF5C00]">Pro Team</span>
                      <span className="px-1.5 py-0.5 rounded-full bg-[#FFDEA8] text-[#7C5800] font-mono text-[9px] font-bold">
                        20% OFF
                      </span>
                    </div>
                    <div className="mt-1 flex items-baseline gap-0.5">
                      <span className="font-headline text-base font-extrabold text-[#1A1A18]">$49</span>
                      <span className="font-mono text-[10px] text-[#605C55]">/mo</span>
                    </div>
                    <div className="mt-2 text-[10px] text-[#1A1A18] space-y-1">
                      <div>✓ Unlimited Seats</div>
                      <div>✓ SAML SSO & Audit</div>
                    </div>
                  </div>
                  <button className="mt-3 w-full py-1 rounded bg-[#FF5C00] text-white text-[10px] font-bold shadow-sm">
                    Active Extraction
                  </button>
                </div>

                {/* Enterprise */}
                <div className="p-3 rounded-xl bg-[#F7F2E9] border border-[#EAE4D9] flex flex-col justify-between">
                  <div>
                    <span className="text-xs font-semibold text-[#605C55]">Enterprise</span>
                    <div className="mt-1 flex items-baseline gap-0.5">
                      <span className="font-headline text-base font-bold text-[#1A1A18]">$199</span>
                      <span className="font-mono text-[10px] text-[#605C55]">/mo</span>
                    </div>
                    <div className="mt-2 text-[10px] text-[#605C55] space-y-1">
                      <div>✓ Custom SLA</div>
                      <div>✓ Dedicated Node</div>
                    </div>
                  </div>
                  <button className="mt-3 w-full py-1 rounded bg-[#E0D8C9] text-[#1A1A18] text-[10px] font-semibold">
                    Contact
                  </button>
                </div>
              </div>

              {/* Breadcrumb Indicator */}
              <div className="mt-4 flex items-center gap-2 px-3 py-1 rounded-full bg-[#FFF3D6] text-[#7C5800] font-mono text-xs border border-[#FFB800]/30">
                <span>Extracted 12 data nodes in 420ms</span>
                <span className="text-[10px] font-bold text-[#FF5C00]">• Schema Matched</span>
              </div>
            </div>

            <div className="pt-3 border-t border-[#EAE4D9] flex items-center justify-between text-xs font-mono text-[#605C55]">
              <span>
                Status:{' '}
                <span className="text-emerald-600 font-bold">
                  {isRunning ? 'Processing...' : 'Idle / Ready'}
                </span>
              </span>
              <span>
                Network Latency: <span className="text-[#1A1A18] font-bold">24ms</span>
              </span>
            </div>
          </div>

          {/* Right Column: Structured Extracted Data (3 cols) */}
          <div className="lg:col-span-3 bg-[#F7F2E9] p-4 flex flex-col justify-between">
            <div className="flex flex-col gap-2.5">
              <div className="flex items-center justify-between pb-1">
                <span className="font-headline font-bold text-xs text-[#1A1A18]">
                  Extracted Output
                </span>
                <button
                  onClick={handleCopy}
                  className="flex items-center gap-1 text-[10px] px-2 py-0.5 rounded bg-white border border-[#EAE4D9] hover:bg-[#F0E9DC] transition-colors font-mono"
                >
                  {copied ? <Check className="w-3 h-3 text-emerald-600" /> : <Copy className="w-3 h-3" />}
                  <span>{copied ? 'Copied' : 'Copy JSON'}</span>
                </button>
              </div>

              {/* Summary Card */}
              <div className="p-3 rounded-xl bg-white border border-[#EAE4D9] shadow-subtle text-xs">
                <span className="font-bold text-[#FF5C00] block mb-1">
                  💡 Agent Takeaway
                </span>
                <p className="text-[11px] text-[#605C55] leading-relaxed">
                  {lastResponse?.extracted_preview
                    ? `${lastResponse.extracted_preview.slice(0, 180)}...`
                    : 'Pro tier offers 20% discount on annual commit, includes SSO and audit logs at $49/mo.'}
                </p>
              </div>

              {/* JSON Payload Display */}
              <div className="p-3 rounded-xl bg-[#121212] text-[#F4F0E9] font-mono text-[10px] shadow-inner overflow-x-auto">
                <div className="text-[9px] text-gray-400 pb-1 flex items-center justify-between border-b border-gray-800">
                  <span>payload.json</span>
                  <span className="text-emerald-400">valid</span>
                </div>
                <pre className="text-[10px] text-emerald-300 leading-relaxed mt-1">
                  <code>{jsonPayload}</code>
                </pre>
              </div>
            </div>

            <div className="pt-3 border-t border-[#EAE4D9] flex items-center justify-between text-[11px] font-mono text-emerald-700">
              <span className="flex items-center gap-1">
                <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600" />
                <span>100% Schema Match</span>
              </span>
              <button className="px-2.5 py-0.5 rounded-full bg-[#E0D8C9] hover:bg-[#D0C8B9] text-[#1A1A18] font-bold text-[10px] transition-colors">
                Export
              </button>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};
