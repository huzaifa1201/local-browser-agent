import React from 'react';
import { Video, Download, Play, FolderOpen } from 'lucide-react';
import { VideoProof } from '../types';

interface VideoGalleryProps {
  videos: VideoProof[];
}

export const VideoGallery: React.FC<VideoGalleryProps> = ({ videos }) => {
  return (
    <div className="p-6 rounded-2xl bg-white border border-[#EAE4D9] shadow-subtle flex flex-col justify-between" id="recordings">
      <div>
        <div className="flex items-center justify-between pb-4 border-b border-[#EAE4D9]">
          <div className="flex items-center gap-2.5">
            <div className="w-8 h-8 rounded-lg bg-[#FFE8DC] flex items-center justify-center text-[#FF5C00]">
              <Video className="w-4 h-4" />
            </div>
            <div>
              <h3 className="font-headline font-bold text-base text-[#1A1A18]">
                Recent Video Proofs
              </h3>
              <p className="text-xs text-[#605C55]">
                Lossless MP4/WebM screen captures stored locally on disk
              </p>
            </div>
          </div>
          <span className="font-mono text-xs px-2.5 py-0.5 rounded-full bg-[#F7F2E9] border border-[#EAE4D9] text-[#605C55] font-semibold">
            {videos.length} Total
          </span>
        </div>

        {/* Video Cards List */}
        <div className="space-y-3 mt-4">
          {videos.map((v) => (
            <div
              key={v.id}
              className="p-3 rounded-xl bg-[#F7F2E9] hover:bg-[#F0E9DC] transition-colors border border-[#EAE4D9] flex items-center justify-between gap-3"
            >
              <div className="flex items-center gap-3">
                <div className="relative w-14 h-11 rounded-lg bg-[#121212] flex items-center justify-center text-[#FFDEA8] shrink-0 shadow-sm">
                  <Play className="w-5 h-5 fill-current" />
                  <span className="absolute bottom-0.5 right-1 text-[8px] font-mono text-white bg-black/80 px-1 rounded">
                    {v.duration_str}
                  </span>
                </div>
                <div className="flex flex-col min-w-0">
                  <span className="font-headline font-bold text-xs text-[#1A1A18] truncate">
                    {v.title}
                  </span>
                  <div className="flex items-center gap-1.5 font-mono text-[10px] text-[#605C55]">
                    <span>{v.resolution}</span>
                    <span>•</span>
                    <span>{v.file_size_mb} MB</span>
                    <span>•</span>
                    <span className="text-emerald-600 font-semibold">{v.status}</span>
                  </div>
                </div>
              </div>

              <a
                href={`/api/videos/download/${v.filename}`}
                download
                className="px-3 py-1.5 rounded-lg bg-white hover:bg-[#FAF6EF] border border-[#EAE4D9] text-[#1A1A18] font-headline text-xs font-semibold flex items-center gap-1.5 transition-all shadow-subtle"
              >
                <Download className="w-3.5 h-3.5 text-[#605C55]" />
                <span>Download</span>
              </a>
            </div>
          ))}
        </div>
      </div>

      <div className="mt-4 pt-3 border-t border-[#EAE4D9] flex items-center justify-between text-xs font-mono text-[#605C55]">
        <span>
          Local Path: <span className="font-bold text-[#1A1A18]">./storage/recordings/</span>
        </span>
        <span className="text-[#FF5C00] font-bold flex items-center gap-1 cursor-pointer hover:underline">
          <FolderOpen className="w-3.5 h-3.5" />
          <span>Open Folder ↗</span>
        </span>
      </div>
    </div>
  );
};
