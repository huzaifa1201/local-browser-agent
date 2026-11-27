import React from 'react';
import { Zap } from 'lucide-react';

interface NavbarProps {
  onQuickRun: () => void;
}

export const Navbar: React.FC<NavbarProps> = ({ onQuickRun }) => {
  return (
    <header className="fixed top-0 left-0 right-0 z-50 bg-[#FAF6EF]/90 backdrop-blur-md border-b border-[#EAE4D9]">
      <div className="max-w-7xl mx-auto h-16 px-6 flex items-center justify-between gap-4">
        {/* Brand */}
        <div className="flex items-center gap-3">
          <div className="w-9 h-9 rounded-xl bg-[#121212] flex items-center justify-center text-[#FF5C00] shadow-sm">
            <Zap className="w-5 h-5 fill-[#FF5C00]" />
          </div>
          <span className="font-headline font-bold text-lg text-[#1A1A18] tracking-tight">
            OpenAgent
          </span>
          <div className="hidden sm:flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-[#FFE8DC] text-[#370E00] font-mono text-xs font-semibold">
            <span className="w-1.5 h-1.5 rounded-full bg-[#FF5C00] animate-pulse" />
            <span>• LOCALHOST :8000</span>
          </div>
        </div>

        {/* Navigation Pills */}
        <nav className="hidden md:flex items-center gap-1 p-1 rounded-full bg-[#F7F2E9] border border-[#EAE4D9]">
          <a
            href="#console"
            className="px-4 py-1 rounded-full font-headline font-semibold text-xs bg-[#E0D8C9] text-[#1A1A18] shadow-sm"
          >
            Console
          </a>
          <a
            href="#workbench"
            className="px-4 py-1 rounded-full font-body text-xs text-[#605C55] hover:text-[#1A1A18] transition-colors"
          >
            Live Workbench
          </a>
          <a
            href="#recordings"
            className="px-4 py-1 rounded-full font-body text-xs text-[#605C55] hover:text-[#1A1A18] transition-colors"
          >
            Recordings Gallery
          </a>
          <a
            href="#proxies"
            className="px-4 py-1 rounded-full font-body text-xs text-[#605C55] hover:text-[#1A1A18] transition-colors"
          >
            Proxy Pool
          </a>
        </nav>

        {/* Status & CTA */}
        <div className="flex items-center gap-3">
          <div className="flex items-center gap-2 px-3 py-1 rounded-full bg-white border border-[#EAE4D9] shadow-subtle text-xs font-mono text-[#605C55]">
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75" />
              <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-500" />
            </span>
            <span>MCP Ready</span>
          </div>

          <button
            onClick={onQuickRun}
            className="flex items-center gap-1.5 px-4 py-1.5 rounded-full bg-[#121212] text-[#F4F0E9] hover:bg-black font-headline text-xs font-semibold transition-all shadow-subtle hover:-translate-y-0.5 active:translate-y-0"
          >
            <span>Quick Run</span>
            <span className="text-[#FFBA20]">⚡</span>
          </button>
        </div>
      </div>
    </header>
  );
};
