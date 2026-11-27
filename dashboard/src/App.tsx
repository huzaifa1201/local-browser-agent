import { useState, useEffect } from 'react';
import { Navbar } from './components/Navbar';
import { CommandCenter } from './components/CommandCenter';
import { Workbench } from './components/Workbench';
import { VideoGallery } from './components/VideoGallery';
import { ProxyManager } from './components/ProxyManager';
import { TaskResponse, VideoProof, ProxyNode } from './types';

export function App() {
  const [taskInput, setTaskInput] = useState(
    'Go to news.ycombinator.com, extract top tech headlines, and record full video proof...'
  );
  const [recordVideo, setRecordVideo] = useState(true);
  const [selectedCountry, setSelectedCountry] = useState('US');
  const [isRunning, setIsRunning] = useState(false);
  const [activeUrl, setActiveUrl] = useState('https://news.ycombinator.com');
  const [lastResponse, setLastResponse] = useState<TaskResponse | null>(null);
  const [logs, setLogs] = useState<string[]>([
    '[INFO] FastMCP Server active on stdio & http',
    '[INFO] Dashboard ready for real-time orchestration',
  ]);

  const [videos, setVideos] = useState<VideoProof[]>([
    {
      id: 'rec_stripe_checkout',
      filename: 'stripe_checkout_flow.webm',
      filepath: 'storage/recordings/stripe_checkout_flow.webm',
      title: 'Stripe Checkout Payment Flow',
      target_url: 'https://checkout.stripe.com/pay',
      duration_str: '01:24',
      file_size_mb: 12.4,
      created_at: 'Just now',
      status: 'Passed',
      resolution: '1080p @60fps',
    },
    {
      id: 'rec_github_audit',
      filename: 'github_org_audit.webm',
      filepath: 'storage/recordings/github_org_audit.webm',
      title: 'GitHub Org Permissions Audit',
      target_url: 'https://github.com/settings/organization',
      duration_str: '00:45',
      file_size_mb: 5.8,
      created_at: '10 mins ago',
      status: 'Passed',
      resolution: '1280x800 @60fps',
    },
  ]);

  const [proxies, setProxies] = useState<ProxyNode[]>([
    {
      id: 'us-east-1',
      country_code: 'US',
      country_name: 'US East (Virginia)',
      flag: '🇺🇸',
      server: 'direct',
      latency_ms: 24,
      status: 'Active',
      is_enabled: true,
    },
    {
      id: 'uk-lon-1',
      country_code: 'UK',
      country_name: 'UK (London Docklands)',
      flag: '🇬🇧',
      server: 'direct',
      latency_ms: 68,
      status: 'Standby',
      is_enabled: true,
    },
    {
      id: 'de-fra-1',
      country_code: 'DE',
      country_name: 'Germany (Frankfurt)',
      flag: '🇩🇪',
      server: 'direct',
      latency_ms: 79,
      status: 'Active',
      is_enabled: true,
    },
    {
      id: 'jp-tyo-1',
      country_code: 'JP',
      country_name: 'Japan (Tokyo-East)',
      flag: '🇯🇵',
      server: 'direct',
      latency_ms: 142,
      status: 'Idle',
      is_enabled: false,
    },
  ]);

  // Fetch backend status, videos, and proxies on load
  const fetchData = async () => {
    try {
      const vidRes = await fetch('/api/videos');
      if (vidRes.ok) {
        const vidData = await vidRes.json();
        if (vidData && vidData.length > 0) setVideos(vidData);
      }

      const proxyRes = await fetch('/api/proxies');
      if (proxyRes.ok) {
        const proxyData = await proxyRes.json();
        if (proxyData && proxyData.length > 0) setProxies(proxyData);
      }
    } catch (e) {
      // Backend not yet running or demo mode
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const handleToggleProxy = async (countryCode: string, enabled: boolean) => {
    setProxies((prev) =>
      prev.map((p) =>
        p.country_code === countryCode
          ? { ...p, is_enabled: enabled, status: enabled ? 'Active' : 'Idle' }
          : p
      )
    );

    try {
      await fetch('/api/proxies/toggle', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ country_code: countryCode, enabled }),
      });
    } catch (e) {
      console.error(e);
    }
  };

  const handleExecute = async () => {
    setIsRunning(true);
    const newLog = `[TASK_START] ${taskInput} (Country: ${selectedCountry}, Video: ${recordVideo ? 'ON' : 'OFF'})`;
    setLogs((prev) => [newLog, ...prev]);

    try {
      const res = await fetch('/api/run-task', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          task: taskInput,
          url: activeUrl,
          country: selectedCountry,
          record_video: recordVideo,
          headless: true,
        }),
      });

      if (res.ok) {
        const data: TaskResponse = await res.json();
        setLastResponse(data);
        setActiveUrl(data.target_url);
        setLogs((prev) => [
          `[TASK_COMPLETE] Finished in ${data.duration_seconds}s. Artifact: ${data.video_path}`,
          ...prev,
        ]);
        fetchData();
      } else {
        const err = await res.json();
        setLogs((prev) => [`[TASK_ERROR] ${err.detail || 'Failed'}`, ...prev]);
      }
    } catch (err: any) {
      setLogs((prev) => [`[TASK_ERROR] Connection error: ${err.message}`, ...prev]);
    } finally {
      setIsRunning(false);
    }
  };

  return (
    <div className="bg-[#FAF6EF] min-h-screen font-body text-[#1A1A18] selection:bg-[#FF5C00] selection:text-white">
      <Navbar onQuickRun={() => document.getElementById('agentTaskInput')?.focus()} />

      <main className="pt-20 pb-16 px-6 max-w-7xl mx-auto flex flex-col gap-10">
        <CommandCenter
          taskInput={taskInput}
          setTaskInput={setTaskInput}
          recordVideo={recordVideo}
          setRecordVideo={setRecordVideo}
          selectedCountry={selectedCountry}
          setSelectedCountry={setSelectedCountry}
          isRunning={isRunning}
          onExecute={handleExecute}
        />

        <Workbench
          activeUrl={activeUrl}
          isRunning={isRunning}
          lastResponse={lastResponse}
          logs={logs}
        />

        <section className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <VideoGallery videos={videos} />
          <ProxyManager proxies={proxies} onToggleProxy={handleToggleProxy} />
        </section>
      </main>

      <footer className="w-full bg-[#F7F2E9] border-t border-[#EAE4D9] py-6 px-6 text-xs text-[#605C55]">
        <div className="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-3 font-mono">
          <div className="flex items-center gap-2">
            <span className="w-2 h-2 rounded-full bg-[#FF5C00]" />
            <span className="font-bold text-[#1A1A18]">OpenAgent Browser Suite</span>
            <span>v1.0.0-react-ts</span>
          </div>
          <div>© 2026 OpenAgent • 100% Local & Open Source</div>
        </div>
      </footer>
    </div>
  );
}

export default App;
