export interface ProxyNode {
  id: string;
  country_code: string;
  country_name: string;
  flag: string;
  server: string;
  latency_ms: number;
  status: 'Active' | 'Standby' | 'Idle' | 'Failed';
  is_enabled: boolean;
}

export interface VideoProof {
  id: string;
  filename: string;
  filepath: string;
  title: string;
  target_url: string;
  duration_str: string;
  file_size_mb: number;
  created_at: string;
  status: string;
  resolution: string;
}

export interface SessionStatus {
  engine: string;
  mcp_status: string;
  active_session: boolean;
  is_recording: boolean;
  current_url: string;
  current_country: string;
}

export interface TaskResponse {
  success: boolean;
  task: string;
  target_url: string;
  page_title: string;
  elapsed_ms: number;
  extracted_preview: string;
  video_path: string;
  duration_seconds: number;
  logs: string[];
}
