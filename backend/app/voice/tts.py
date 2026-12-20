import asyncio
import uuid
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
from backend.app.config import Config
from backend.app.utils.privacy import mask_sensitive_identifiers

SUPPORTED_AUDIO_LANGS = ("en", "kn", "hi", "te", "ta", "ml", "mr", "bn", "gu", "pa")

LANG_LOCALE_MAP = {
    "en": "en-IN",
    "kn": "kn-IN",
    "hi": "hi-IN",
    "te": "te-IN",
    "ta": "ta-IN",
    "ml": "ml-IN",
    "mr": "mr-IN",
    "bn": "bn-IN",
    "gu": "gu-IN",
    "pa": "pa-IN",
}

NEURAL_VOICES = {
    "en": [
        {"id": "en-IN-NeerjaNeural", "name": "Neerja (Indian English - Female)", "lang": "en-IN"},
        {"id": "en-IN-PrabhatNeural", "name": "Prabhat (Indian English - Male)", "lang": "en-IN"},
    ],
    "kn": [
        {"id": "kn-IN-SapnaNeural", "name": "Sapna (ಕನ್ನಡ - Female)", "lang": "kn-IN"},
        {"id": "kn-IN-GaganNeural", "name": "Gagan (ಕನ್ನಡ - Male)", "lang": "kn-IN"},
    ],
    "hi": [
        {"id": "hi-IN-SwaraNeural", "name": "Swara (हिन्दी - Female)", "lang": "hi-IN"},
        {"id": "hi-IN-MadhurNeural", "name": "Madhur (हिन्दी - Male)", "lang": "hi-IN"},
    ],
    "te": [
        {"id": "te-IN-ShrutiNeural", "name": "Shruti (తెలుగు - Female)", "lang": "te-IN"},
        {"id": "te-IN-MohanNeural", "name": "Mohan (తెలుగు - Male)", "lang": "te-IN"},
    ],
    "ta": [
        {"id": "ta-IN-PallaviNeural", "name": "Pallavi (தமிழ் - Female)", "lang": "ta-IN"},
        {"id": "ta-IN-ValluvarNeural", "name": "Valluvar (தமிழ் - Male)", "lang": "ta-IN"},
    ],
    "ml": [
        {"id": "ml-IN-SobhanaNeural", "name": "Sobhana (മലയാളം - Female)", "lang": "ml-IN"},
        {"id": "ml-IN-MidhunNeural", "name": "Midhun (മലയാളം - Male)", "lang": "ml-IN"},
    ],
    "mr": [
        {"id": "mr-IN-AarohiNeural", "name": "Aarohi (मराठी - Female)", "lang": "mr-IN"},
        {"id": "mr-IN-ManoharNeural", "name": "Manohar (मराठी - Male)", "lang": "mr-IN"},
    ],
    "bn": [
        {"id": "bn-IN-TanishaaNeural", "name": "Tanishaa (বাংলা - Female)", "lang": "bn-IN"},
        {"id": "bn-IN-BashkarNeural", "name": "Bashkar (বাংলা - Male)", "lang": "bn-IN"},
    ],
    "gu": [
        {"id": "gu-IN-DhwaniNeural", "name": "Dhwani (ગુજરાતી - Female)", "lang": "gu-IN"},
        {"id": "gu-IN-NiranjanNeural", "name": "Niranjan (ગુજરાતી - Male)", "lang": "gu-IN"},
    ],
    # Edge-TTS has no Punjabi voice; routes cleanly to native Gurmukhi gTTS ('pa')
    "pa": [],
}

_CACHED_LOCAL_VOICES: Optional[Dict[str, Any]] = None


def _scan_sapi_voices() -> Dict[str, Any]:
    global _CACHED_LOCAL_VOICES
    if _CACHED_LOCAL_VOICES is not None:
        return _CACHED_LOCAL_VOICES

    voices_list: List[Dict[str, str]] = []
    lang_support = {loc: False for loc in LANG_LOCALE_MAP.values()}
    engine_available = False

    co_init = False
    try:
        import pythoncom

        pythoncom.CoInitialize()
        co_init = True
    except Exception:
        pass

    try:
        import pyttsx3

        engine = pyttsx3.init()
        engine_available = True
        for v in engine.getProperty("voices") or []:
            vid = str(getattr(v, "id", ""))
            vname = str(getattr(v, "name", ""))
            vlangs = [str(x) for x in (getattr(v, "languages", []) or [])]
            joined = f"{vid} {vname} {' '.join(vlangs)}".lower()
            lang_code = "en-US"
            if "en-in" in joined or "india" in joined or "heera" in joined or "ravi" in joined:
                lang_code = "en-IN"
                lang_support["en-IN"] = True
            elif "english" in joined or "en_" in joined or "en-" in joined or "david" in joined or "zira" in joined:
                lang_code = "en-IN"
                lang_support["en-IN"] = True
            if "kn-in" in joined or "kannada" in joined:
                lang_code = "kn-IN"
                lang_support["kn-IN"] = True
            if "hi-in" in joined or "hindi" in joined or "kalpana" in joined or "hemant" in joined:
                lang_code = "hi-IN"
                lang_support["hi-IN"] = True
            if "te-in" in joined or "telugu" in joined:
                lang_code = "te-IN"
                lang_support["te-IN"] = True

            voices_list.append({"id": vid, "name": vname, "lang": lang_code, "provider": "local_sapi5"})
        try:
            engine.stop()
        except Exception:
            pass
    except Exception:
        pass
    finally:
        if co_init:
            try:
                import pythoncom

                pythoncom.CoUninitialize()
            except Exception:
                pass

    _CACHED_LOCAL_VOICES = {
        "engine_available": engine_available,
        "voices": voices_list,
        "lang_support": lang_support,
    }
    return _CACHED_LOCAL_VOICES


def get_system_tts_voices(allow_external: bool = False) -> Dict[str, Any]:
    """Inspect local SAPI5 voices and Edge-TTS / gTTS neural voice availability."""
    sapi = _scan_sapi_voices()
    voices_list = sapi["voices"]
    lang_support = dict(sapi["lang_support"])
    engine_available = sapi["engine_available"]

    neural_available = False
    try:
        import edge_tts  # noqa: F401
        neural_available = True
    except Exception:
        try:
            import gtts  # noqa: F401
            neural_available = True
        except Exception:
            neural_available = False

    if allow_external and neural_available:
        lang_support = {loc: True for loc in LANG_LOCALE_MAP.values()}

    return {
        "local_engine_available": engine_available,
        "neural_engine_available": neural_available,
        "allow_external_voice": allow_external,
        "voices": voices_list,
        "neural_voices": NEURAL_VOICES,
        "language_support": lang_support,
        "supported_languages": list(SUPPORTED_AUDIO_LANGS),
        "privacy_note": "Supports 10 spoken languages: English, Kannada, Hindi, Telugu, Tamil, Malayalam, Marathi, Bengali, Gujarati, and Punjabi.",
    }


def _rate_to_edge_str(rate: float) -> str:
    pct = int(round((float(rate) - 1.0) * 100))
    pct = max(-40, min(50, pct))
    return f"+{pct}%" if pct >= 0 else f"{pct}%"


async def _edge_tts_to_bytes(text: str, voice: str, rate_str: str) -> Tuple[bytes, float]:
    import edge_tts

    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate_str)
    buf = bytearray()
    last_end_ticks = 0
    async for chunk in communicate.stream():
        ctype = chunk.get("type")
        if ctype == "audio":
            buf.extend(chunk["data"])
        elif ctype in ("WordBoundary", "SentenceBoundary"):
            offset = int(chunk.get("offset", 0) or 0)
            dur = int(chunk.get("duration", 0) or 0)
            if offset + dur > last_end_ticks:
                last_end_ticks = offset + dur
    return bytes(buf), round(last_end_ticks / 10_000_000.0, 2) if last_end_ticks > 0 else 0.0


def _split_speech_chunks(text: str, max_chars: int = 380) -> List[str]:
    import re

    clean = " ".join((text or "").split())
    if len(clean) <= max_chars:
        return [clean] if clean else []

    sentences = [s.strip() for s in re.split(r"(?<=[.!?।])\s+", clean) if s.strip()]
    chunks: List[str] = []
    cur = ""
    for sent in sentences:
        if len(cur) + len(sent) + 1 <= max_chars:
            cur = f"{cur} {sent}".strip()
        else:
            if cur:
                chunks.append(cur)
            cur = sent
    if cur:
        chunks.append(cur)
    return chunks or [clean]


def _run_async_coro(coro, timeout_sec: float = 18.0):
    loop = asyncio.new_event_loop()
    try:
        return loop.run_until_complete(asyncio.wait_for(coro, timeout=timeout_sec))
    finally:
        try:
            loop.close()
        except Exception:
            pass


def _edge_tts_to_file(text: str, voice: str, rate_str: str, out_path: Path, timeout_sec: float = 18.0) -> float:
    from concurrent.futures import ThreadPoolExecutor

    chunks = _split_speech_chunks(text, max_chars=380)
    if len(chunks) <= 1:
        audio_bytes, dur = _run_async_coro(_edge_tts_to_bytes(text, voice, rate_str), timeout_sec=timeout_sec)
        out_path.write_bytes(audio_bytes)
        return dur or round(len(audio_bytes) / 6000.0, 2)

    def _synth_chunk(chunk_text: str) -> Tuple[bytes, float]:
        return _run_async_coro(_edge_tts_to_bytes(chunk_text, voice, rate_str), timeout_sec=timeout_sec)

    with ThreadPoolExecutor(max_workers=min(4, len(chunks))) as pool:
        results = list(pool.map(_synth_chunk, chunks))

    combined = b"".join(b for b, _ in results)
    total_dur = round(sum(d for _, d in results), 2)
    out_path.write_bytes(combined)
    return total_dur or round(len(combined) / 6000.0, 2)


def _estimate_mp3_duration(path: Path) -> float:
    """Estimate MP3 duration cleanly using first valid MPEG Layer III frame bitrate."""
    try:
        data = path.read_bytes()
        size = len(data)
        if size <= 128:
            return 0.0
        # Bitrate tables (kbps) for Layer III: MPEG1 vs MPEG2/2.5
        br_v1 = [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0]
        br_v2 = [0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160, 0]
        for i in range(min(2048, size - 4)):
            if data[i] == 0xFF and (data[i + 1] & 0xE0) == 0xE0:
                ver_bits = (data[i + 1] >> 3) & 0x03
                br_idx = (data[i + 2] >> 4) & 0x0F
                kbps = br_v1[br_idx] if ver_bits == 3 else br_v2[br_idx]
                if kbps > 0:
                    return round((size * 8.0) / (kbps * 1000.0), 2)
        return round(size / 6000.0, 2)
    except Exception:
        return 0.0


def synthesize_local_speech(
    text: str,
    lang: str = "en",
    rate: float = 0.96,
    volume: float = 1.0,
    voice_id: Optional[str] = None,
    allow_external: bool = True,
) -> Dict[str, Any]:
    """
    Generate speech audio across all 10 supported spoken languages:
    en, kn, hi, te, ta, ml, mr, bn, gu (Edge-TTS Neural primary + gTTS fallback) and pa (gTTS native Gurmukhi).
    """
    if lang not in SUPPORTED_AUDIO_LANGS:
        return {
            "audio_available": False,
            "language": lang,
            "reason": f"Unsupported audio language '{lang}'. Supported: {', '.join(SUPPORTED_AUDIO_LANGS)}.",
        }

    target_code = LANG_LOCALE_MAP[lang]
    status = get_system_tts_voices(allow_external=allow_external)

    safe_text = mask_sensitive_identifiers(text)[:8500]
    if not safe_text.strip():
        return {
            "audio_available": False,
            "language": target_code,
            "reason": "No spoken explanation text was provided.",
        }

    out_dir = Config.OUTPUT_DIR / "audio"
    out_dir.mkdir(parents=True, exist_ok=True)

    matching_local = [v for v in status["voices"] if v["lang"] == target_code]

    # 1. Natural Neural / Cloud TTS (Edge-TTS when voice exists, gTTS native for 'pa' or fallback)
    if allow_external:
        neural_candidates = NEURAL_VOICES.get(lang, [])
        filename = f"tts_{lang}_{uuid.uuid4().hex[:10]}.mp3"
        out_path = out_dir / filename
        edge_err: Optional[str] = None

        if neural_candidates:
            chosen_voice = (
                voice_id
                if voice_id and any(v["id"] == voice_id for v in neural_candidates)
                else neural_candidates[0]["id"]
            )
            try:
                duration_sec = _edge_tts_to_file(
                    safe_text,
                    chosen_voice,
                    _rate_to_edge_str(rate),
                    out_path,
                    timeout_sec=18.0,
                )
                if out_path.exists() and out_path.stat().st_size > 200:
                    return {
                        "audio_available": True,
                        "language": target_code,
                        "voice_name": chosen_voice,
                        "provider": "neural_edge_tts",
                        "audio_url": f"/api/voice/audio/{filename}",
                        "filename": filename,
                        "duration_seconds": duration_sec or _estimate_mp3_duration(out_path),
                    }
            except Exception as exc:
                edge_err = str(exc) or type(exc).__name__
                if out_path.exists() and out_path.stat().st_size <= 200:
                    out_path.unlink(missing_ok=True)

        # gTTS native synthesis (primary for Punjabi 'pa', and backup for all others)
        try:
            from gtts import gTTS

            tts = gTTS(text=safe_text, lang=lang, slow=(rate < 0.85))
            tts.save(str(out_path))
            if out_path.exists() and out_path.stat().st_size > 200:
                return {
                    "audio_available": True,
                    "language": target_code,
                    "voice_name": f"gTTS ({target_code} - Native)",
                    "provider": "gtts",
                    "audio_url": f"/api/voice/audio/{filename}",
                    "filename": filename,
                    "duration_seconds": _estimate_mp3_duration(out_path),
                }
        except Exception as exc:
            if not matching_local:
                return {
                    "audio_available": False,
                    "language": target_code,
                    "reason": f"Audio generation failed ({edge_err or exc}). Please check internet connection and retry.",
                }

    # 2. Local offline SAPI5 fallback (strictly matching language)
    if not status["local_engine_available"] or not matching_local:
        return {
            "audio_available": False,
            "language": target_code,
            "reason": (
                f"No offline {target_code} voice is installed on this device and cloud neural TTS could not be reached. Please check connectivity and retry."
            ),
        }

    selected_id = (
        voice_id
        if voice_id and any(v["id"] == voice_id for v in matching_local)
        else matching_local[0]["id"]
    )
    filename = f"tts_{lang}_{uuid.uuid4().hex[:10]}.wav"
    out_path = out_dir / filename

    co_init = False
    try:
        import pythoncom

        pythoncom.CoInitialize()
        co_init = True
    except Exception:
        pass

    try:
        import pyttsx3

        engine = pyttsx3.init()
        engine.setProperty("voice", selected_id)
        base_rate = engine.getProperty("rate") or 180
        engine.setProperty("rate", max(90, min(320, int(base_rate * float(rate)))))
        engine.setProperty("volume", max(0.0, min(1.0, float(volume))))
        engine.save_to_file(safe_text, str(out_path))
        engine.runAndWait()
        try:
            engine.stop()
        except Exception:
            pass

        if out_path.exists() and out_path.stat().st_size > 44:
            # Estimate duration from WAV file size (22050Hz * 2 bytes/sample mono = 44100 bytes/sec)
            est_dur = round(max(1.0, (out_path.stat().st_size - 44) / 44100.0), 2)
            return {
                "audio_available": True,
                "language": target_code,
                "voice_name": matching_local[0]["name"],
                "provider": "local_sapi5",
                "audio_url": f"/api/voice/audio/{filename}",
                "filename": filename,
                "duration_seconds": est_dur,
            }
    except Exception as exc:
        return {
            "audio_available": False,
            "language": target_code,
            "reason": f"Local speech synthesis failed: {exc}",
        }
    finally:
        if co_init:
            try:
                import pythoncom

                pythoncom.CoUninitialize()
            except Exception:
                pass

    return {
        "audio_available": False,
        "language": target_code,
        "reason": "Unable to generate audio file.",
    }
