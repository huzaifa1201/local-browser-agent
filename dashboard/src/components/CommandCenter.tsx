import React from 'react';
import { Sparkles, Video, VideoOff, Zap, ArrowUpRight } from 'lucide-react';

interface CommandCenterProps {
  taskInput: string;
  setTaskInput: (val: string) => void;
  recordVideo: boolean;
  setRecordVideo: (val: boolean) => void;
  selectedCountry: string;
  setSelectedCountry: (val: string) => void;
  isRunning: boolean;
  onExecute: () => void;
}

export const CommandCenter: React.FC<CommandCenterProps> = ({
  taskInput,
  setTaskInput,
  recordVideo,
  setRecordVideo,
  selectedCountry,
  setSelectedCountry,
  isRunning,
  onExecute,
}) => {
  return (
    <section className="flex flex-col items-center text-center pt-6" id="console">
      {/* Top Tag Pill */}
      <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-white border border-[#EAE4D9] shadow-subtle text-xs text-[#605C55] mb-4">
        <span className="w-2 h-2 rounded-full bg-[#FF5C00] animate-pulse" />
        <span className="font-mono font-bold text-[#1A1A18]">100% Local & Free</span>
        <span>•</span>
        <span>Playwright Headless + Native Video Recording + Multi-Country Proxies ✨</span>
      </div>

      {/* Main Headline */}
      <h1 className="font-headline text-4xl sm:text-5xl lg:text-6xl font-extrabold text-[#1A1A18] tracking-tight leading-tight">
        Automate <span className="italic font-light text-[#FF5C00]">any</span> browser task
        <span className="block text-[#121212]">with AI Agents.</span>
      </h1>
      <p className="mt-3 max-w-2xl text-[#605C55] text-base font-body">
        Control local browser sessions in natural language. Powered by automated CDP, self-healing Playwright scripts, and real-time screen capture.
      </p>

      {/* Prompt Command Card */}
      <div className="w-full max-w-3xl mt-8 p-3.5 rounded-2xl bg-white border border-[#EAE4D9] shadow-card transition-shadow">
        <div className="flex items-center bg-[#F7F2E9] rounded-xl px-4 py-3 border border-[#EAE4D9] shadow-inner">
          <Sparkles className="w-5 h-5 text-[#FF5C00] mr-3 shrink-0" />
          <input
            id="agentTaskInput"
            type="text"
            className="w-full bg-transparent text-sm text-[#1A1A18] placeholder-[#605C55]/60 focus:outline-none font-body"
            placeholder="Describe your browser task in natural language..."
            value={taskInput}
            onChange={(e) => setTaskInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Enter' && !isRunning) onExecute();
            }}
          />
          <div className="hidden sm:flex items-center gap-1 px-2 py-0.5 rounded bg-[#E0D8C9] text-[#605C55] font-mono text-[11px] select-none">
            <span>⌘</span>
            <span>K</span>
          </div>
        </div>

        {/* Quick Toggles Row */}
        <div className="mt-3 flex flex-wrap items-center justify-between gap-3 pt-1">
          <div className="flex flex-wrap items-center gap-2">
            {/* Video Recording Toggle */}
            <button
              onClick={() => setRecordVideo(!recordVideo)}
              className={`flex items-center gap-1.5 px-3.5 py-1.5 rounded-full text-xs font-semibold transition-all border ${
                recordVideo
                  ? 'bg-[#FFE8DC] text-[#370E00] border-[#FF5C00]/30 shadow-sm'
                  : 'bg-[#F0E9DC] text-[#605C55] border-[#EAE4D9]'
              }`}
            >
              {recordVideo ? (
                <>
                  <span className="w-2 h-2 rounded-full bg-[#FF5C00] animate-ping" />
                  <Video className="w-3.5 h-3.5 text-[#FF5C00]" />
                  <span>Video Recording:</span>
                  <span className="font-mono font-bold text-[#FF5C00]">ON (60fps)</span>
                </>
              ) : (
                <>
                  <span className="w-2 h-2 rounded-full bg-gray-400" />
                  <VideoOff className="w-3.5 h-3.5 text-[#605C55]" />
                  <span>Video Recording:</span>
                  <span className="font-mono font-bold text-[#605C55]">OFF</span>
                </>
              )}
            </button>

            {/* Proxy Country Dropdown */}
            <div className="relative">
              <select
                value={selectedCountry}
                onChange={(e) => setSelectedCountry(e.target.value)}
                className="flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-[#F0E9DC] text-xs font-medium text-[#1A1A18] border border-[#EAE4D9] focus:outline-none cursor-pointer"
              >
                <option value="US">🇺🇸 US East (Virginia) • 24ms</option>
                <option value="UK">🇬🇧 UK (London Docklands) • 68ms</option>
                <option value="DE">🇩🇪 Germany (Frankfurt) • 79ms</option>
                <option value="JP">🇯🇵 Japan (Tokyo-East) • 142ms</option>
              </select>
            </div>

            {/* Mode Badge */}
            <div className="hidden sm:flex items-center gap-1 px-3 py-1.5 rounded-full bg-[#F7F2E9] border border-[#EAE4D9] text-xs text-[#605C55] font-mono">
              <Zap className="w-3.5 h-3.5 text-amber-500 fill-amber-500" />
              <span>Chromium Headless</span>
            </div>
          </div>

          {/* Run Action Button */}
          <button
            onClick={onExecute}
            disabled={isRunning}
            className="flex items-center gap-2 px-6 py-2 rounded-full bg-[#121212] text-[#F4F0E9] hover:bg-black font-headline text-xs font-semibold transition-all shadow-subtle hover:-translate-y-0.5 active:translate-y-0 disabled:opacity-60 disabled:pointer-events-none"
          >
            <span>{isRunning ? 'Executing Task...' : 'Run Agent Task'}</span>
            <ArrowUpRight className="w-4 h-4 text-[#FFBA20]" />
          </button>
        </div>
      </div>
    </section>
  );
};
