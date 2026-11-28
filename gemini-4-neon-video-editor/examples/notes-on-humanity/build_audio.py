import os
import subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, filtfilt

RAW = "/Users/vipin/Desktop/Neon/humanity-film/raw"
OUT = "/Users/vipin/Desktop/Neon/humanity-film/out"
os.makedirs(OUT, exist_ok=True)

SR = 48000
TRACK_START = 31.50   # Cornfield Chase solitary piano entrance (Swell 1 at +11.0s, Swell 2 at +52.5s, Finale breath at +87.75s)
TOTAL_DUR = 95.00
N_SAMPLES = int(round(TOTAL_DUR * SR))


def load_wav_stereo(path):
    sr, d = wavfile.read(path)
    if d.dtype == np.int16:
        d = d.astype(np.float64) / 32768.0
    elif d.dtype == np.int32:
        d = d.astype(np.float64) / 2147483648.0
    else:
        d = d.astype(np.float64)
    if d.ndim == 1:
        d = np.stack([d, d], axis=1)
    elif d.shape[1] > 2:
        d = d[:, :2]
    assert sr == SR, f"Expected {SR}, got {sr}"
    return d


def extract_wav(src_mp4, t0, t1, out_wav):
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}",
            "-i", src_mp4,
            "-vn", "-ac", "2", "-ar", str(SR), "-sample_fmt", "s16",
            out_wav,
        ],
        check=True,
    )
    return load_wav_stereo(out_wav)


def lowpass(sig, cutoff):
    b, a = butter(3, cutoff / (SR / 2), btype="low")
    return filtfilt(b, a, sig, axis=0)


def bandpass(sig, lo, hi):
    b, a = butter(3, [lo / (SR / 2), hi / (SR / 2)], btype="band")
    return filtfilt(b, a, sig, axis=0)


def normalize_rms(sig, target_rms=0.06):
    rms = np.sqrt(np.mean(sig ** 2)) + 1e-9
    return sig * (target_rms / rms)


def fade(sig, fi_s=0.8, fo_s=1.2):
    out = sig.copy()
    fi = min(int(fi_s * SR), len(out) // 2)
    fo = min(int(fo_s * SR), len(out) // 2)
    if fi > 0:
        out[:fi] *= np.linspace(0.0, 1.0, fi)[:, None]
    if fo > 0:
        out[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
    return out


def mix_at(buf, sig, start_s, gain=1.0):
    i0 = int(round(start_s * SR))
    if i0 < 0:
        sig = sig[-i0:]
        i0 = 0
    i1 = min(i0 + len(sig), len(buf))
    if i1 > i0:
        buf[i0:i1] += sig[: i1 - i0] * gain


def synth_warm_wind_air(dur=12.0, amp=0.018):
    """Whisper-soft organic breeze / room warmth under the opening solo piano."""
    n = int(dur * SR)
    rng = np.random.default_rng(7)
    w = rng.normal(0, 1.0, (n, 2))
    w = bandpass(w, 120, 680)
    t = np.linspace(0, dur, n, endpoint=False)
    swell = 0.65 + 0.35 * np.sin(2 * np.pi * 0.14 * t)
    w = normalize_rms(w, amp) * swell[:, None]
    return fade(w, 1.8, 2.5)


def synth_sub_bloom(dur=3.5, f_start=62.0, f_end=36.0, amp=0.14):
    """Warm, soft cinematic sub-swell (not harsh EDM boom) supporting orchestral peaks."""
    t = np.linspace(0, dur, int(dur * SR), endpoint=False)
    freq = f_end + (f_start - f_end) * np.exp(-t * 1.4)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    env = (1.0 - np.exp(-t * 3.5)) * np.exp(-t * 0.85)
    sig = np.sin(phase) * env * amp
    return fade(np.stack([sig, sig], axis=1), 0.08, 0.9)


def main():
    # 1. Load Hans Zimmer - Cornfield Chase (31.50s -> 126.50s = 95.00s)
    full = load_wav_stereo(f"{RAW}/music_cornfield.wav")
    i0 = int(round(TRACK_START * SR))
    score = full[i0 : i0 + N_SAMPLES].copy()
    if len(score) < N_SAMPLES:
        pad = np.zeros((N_SAMPLES - len(score), 2), dtype=np.float64)
        score = np.vstack([score, pad])

    # Gentle intro fade-in (1.6s) and preserve natural reverberant silence tail to 95.0s
    score = fade(score, fi_s=1.6, fo_s=2.2)

    # Gentle loudness boost on the quiet piano opening so every crystalline note feels intimate on laptop speakers
    env_gain = np.ones((N_SAMPLES, 1), dtype=np.float64)
    # 0..10.5s: gently lift quiet piano by +4.5 dB (1.65x), smoothly easing to 1.0x at 11.0s Swell 1!
    t_axis = np.arange(N_SAMPLES) / SR
    lift_mask = np.clip((11.0 - t_axis) / 1.5, 0.0, 1.0)
    env_gain[:, 0] = 1.0 + 0.58 * lift_mask
    # Preserve natural dramatic lift at finale
    score *= env_gain

    mix = score * 0.92

    # 2. Delicate tactile real-world ambient textures tucked softly under the score
    # Warm opening breath under the opening eye & stars (0.0 -> 11.5s)
    mix_at(mix, synth_warm_wind_air(11.5, amp=0.014), 0.0)

    # Subtle sub-warmth on Swell 1 (11.0s) and Swell 2 (52.5s)
    mix_at(mix, synth_sub_bloom(3.4, 58, 36, amp=0.11), 10.95)
    mix_at(mix, synth_sub_bloom(4.2, 64, 34, amp=0.15), 52.45)

    # Tactile rocket rumble under Artemis I liftoff (52.5s -> 62.5s), low-passed warm & deep
    try:
        rocket_aud = extract_wav(f"{RAW}/rocket_artemis.mp4", 27.5, 38.0, f"{OUT}/tmp_rocket.wav")
        rocket_aud = fade(normalize_rms(lowpass(rocket_aud, 290), 0.055), 1.4, 2.0)
        mix_at(mix, rocket_aud, 52.5, gain=1.0)
    except Exception as e:
        print("Rocket ambient skipped:", e)

    # Ethereal distant stadium chorus shimmer (67.5s -> 72.8s)
    try:
        crowd_aud = extract_wav(f"{RAW}/crowd_coldplay.mp4", 41.0, 46.8, f"{OUT}/tmp_crowd.wav")
        crowd_aud = fade(normalize_rms(bandpass(crowd_aud, 320, 2800), 0.028), 1.0, 1.4)
        mix_at(mix, crowd_aud, 67.3, gain=1.0)
    except Exception as e:
        print("Crowd ambient skipped:", e)

    # Mastering: warm soft limiter + peak normalize to -0.8 dBFS (~0.912)
    mix = np.tanh(mix * 1.12)
    peak = np.max(np.abs(mix)) + 1e-9
    mix = mix * (0.912 / peak)

    # Ensure pure silence at very end (94.2 -> 95.0s)
    fo_i = int(93.8 * SR)
    mix[fo_i:] *= np.linspace(1.0, 0.0, N_SAMPLES - fo_i)[:, None]

    out_wav = f"{OUT}/master_audio.wav"
    wavfile.write(out_wav, SR, (mix * 32767.0).astype(np.int16))
    print(f"Master audio written: {out_wav} ({TOTAL_DUR:.2f}s, peak={np.max(np.abs(mix)):.3f})")


if __name__ == "__main__":
    main()
