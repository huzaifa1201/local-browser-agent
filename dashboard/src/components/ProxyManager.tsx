import React from 'react';
import { Globe, ShieldCheck } from 'lucide-react';
import { ProxyNode } from '../types';

interface ProxyManagerProps {
  proxies: ProxyNode[];
  onToggleProxy: (countryCode: string, enabled: boolean) => void;
}

export const ProxyManager: React.FC<ProxyManagerProps> = ({ proxies, onToggleProxy }) => {
  return (
    <div className="p-6 rounded-2xl bg-white border border-[#EAE4D9] shadow-subtle flex flex-col justify-between" id="proxies">
      <div>
        <div className="flex items-center justify-between pb-4 border-b border-[#EAE4D9]">
          <div className="flex items-center gap-2.5">
            <div className="w-8 h-8 rounded-lg bg-[#FFE8DC] flex items-center justify-center text-[#FF5C00]">
              <Globe className="w-4 h-4" />
            </div>
            <div>
              <h3 className="font-headline font-bold text-base text-[#1A1A18]">
                Residential Proxy Gateway
              </h3>
              <p className="text-xs text-[#605C55]">
                Ultra-low latency residential network bypass nodes
              </p>
            </div>
          </div>
          <span className="flex items-center gap-1 font-mono text-xs text-emerald-600 bg-emerald-50 px-2.5 py-0.5 rounded-full font-bold border border-emerald-200">
            <ShieldCheck className="w-3.5 h-3.5 text-emerald-600" />
            <span>0 Captchas</span>
          </span>
        </div>

        {/* Multi-country Proxy List */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 mt-4">
          {proxies.map((p) => (
            <div
              key={p.id}
              className="p-3 rounded-xl bg-[#F7F2E9] border border-[#EAE4D9] flex items-center justify-between"
            >
              <div className="flex items-center gap-2.5">
                <span className="text-xl">{p.flag}</span>
                <div className="flex flex-col">
                  <span className="font-headline font-bold text-xs text-[#1A1A18]">
                    {p.country_name}
                  </span>
                  <span className="font-mono text-[10px] text-emerald-600 font-semibold">
                    {p.latency_ms}ms latency
                  </span>
                </div>
              </div>

              {/* Interactive Toggle Button */}
              <button
                onClick={() => onToggleProxy(p.country_code, !p.is_enabled)}
                className={`w-9 h-5 rounded-full transition-colors p-0.5 flex items-center ${
                  p.is_enabled ? 'bg-[#FF5C00] justify-end' : 'bg-gray-300 justify-start'
                }`}
              >
                <span className="w-4 h-4 rounded-full bg-white shadow-sm" />
              </button>
            </div>
          ))}
        </div>
      </div>

      <div className="mt-4 pt-3 border-t border-[#EAE4D9] flex items-center justify-between text-xs font-mono text-[#605C55]">
        <span>Pool: 24,000 IPs • Automatic Residential Rotation</span>
        <span className="text-emerald-600 font-bold">99.98% Success</span>
      </div>
    </div>
  );
};
