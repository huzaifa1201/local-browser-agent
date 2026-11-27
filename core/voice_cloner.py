"""
Voice Cloning & AI Narration Module for OpenAgent Browser Suite
Supports Zero-Shot Voice Cloning via F5-TTS and Coqui XTTS-v2.
Allows AI agents to narrate browser actions using the user's exact cloned voice!
"""
import os
import sys
from pathlib import Path
from typing import Optional

STORAGE_DIR = Path("storage/recordings")
STORAGE_DIR.mkdir(parents=True, exist_ok=True)

class VoiceCloner:
    def __init__(self, backend: str = "auto"):
        """
        backend: 'f5-tts', 'xtts', or 'auto'
        """
        self.backend = backend
        self.tts_model = None

    def clone_voice(
        self,
        text: str,
        reference_audio: str,
        output_filename: str = "agent_narration.wav",
        language: str = "en"
    ) -> str:
        """
        Clones voice from reference_audio and speaks the input text.
        
        Args:
            text: Text to speak/narrate.
            reference_audio: Path to a 3-10 second clear .wav audio sample of the target voice.
            output_filename: Output .wav audio file name in storage/recordings/
            language: 'en', 'ur', etc.
            
        Returns:
            Absolute path to generated audio file.
        """
        ref_path = Path(reference_audio)
        if not ref_path.exists():
            raise FileNotFoundError(f"Reference voice audio file not found: {reference_audio}")

        output_path = STORAGE_DIR / output_filename

        # Try F5-TTS first
        if self.backend in ["f5-tts", "auto"]:
            try:
                from f5_tts.api import F5TTS
                print(f"🎙️ Generating narration using F5-TTS with voice sample: {ref_path.name}")
                f5tts = F5TTS()
                wav, sr, _ = f5tts.infer(
                    ref_file=str(ref_path.resolve()),
                    ref_text="",
                    gen_text=text
                )
                import soundfile as sf
                sf.write(str(output_path), wav, sr)
                print(f"✅ Voice narration saved to: {output_path}")
                return str(output_path.resolve())
            except ImportError:
                if self.backend == "f5-tts":
                    raise ImportError("F5-TTS is not installed. Run: pip install git+https://github.com/SWivid/F5-TTS.git")

        # Try Coqui XTTS-v2
        if self.backend in ["xtts", "auto"]:
            try:
                from TTS.api import TTS
                print(f"🎙️ Generating narration using Coqui XTTS-v2 with voice sample: {ref_path.name}")
                tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")
                tts.tts_to_file(
                    text=text,
                    speaker_wav=str(ref_path.resolve()),
                    language=language,
                    file_path=str(output_path)
                )
                print(f"✅ Voice narration saved to: {output_path}")
                return str(output_path.resolve())
            except ImportError:
                if self.backend == "xtts":
                    raise ImportError("Coqui TTS is not installed. Run: pip install TTS")

        raise RuntimeError(
            "No voice cloning engine installed! Please install either F5-TTS:\n"
            "  pip install git+https://github.com/SWivid/F5-TTS.git soundfile\n"
            "or Coqui XTTS-v2:\n"
            "  pip install TTS"
        )

# Global helper instance
voice_cloner = VoiceCloner()
