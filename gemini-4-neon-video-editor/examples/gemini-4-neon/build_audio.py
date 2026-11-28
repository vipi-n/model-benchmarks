import os
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, filtfilt

SRC_WAV = "/Users/vipin/Desktop/Neon/neon-v2/raw/music_canyouhear.wav"
OUT = "/Users/vipin/Desktop/Neon/neon-v3/out"
os.makedirs(OUT, exist_ok=True)

SR = 48000
DUR = 106.00
N = int(round(DUR * SR))
FPS = 24
N_FRAMES = int(round(DUR * FPS))


def load_wav(path):
    sr, d = wavfile.read(path)
    d = d.astype(np.float64) / 32768.0 if d.dtype == np.int16 else d.astype(np.float64)
    if d.ndim == 1:
        d = np.stack([d, d], axis=1)
    assert sr == SR
    return d[:, :2]


def lowpass(sig, cutoff):
    b, a = butter(3, cutoff / (SR / 2), btype="low")
    return filtfilt(b, a, sig, axis=0)


def synth_warm_sub(dur=2.8, f0=68.0, f1=30.0, amp=0.22):
    """Deep, invisible cinema theater sub-bass reinforcement (felt in chest, never harsh)."""
    t = np.linspace(0, dur, int(dur * SR), endpoint=False)
    freq = f1 + (f0 - f1) * np.exp(-t * 2.8)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    env = (1.0 - np.exp(-t * 28.0)) * np.exp(-t * 1.25)
    sig = np.sin(phase) * env * amp
    return np.stack([sig, sig], axis=1)


def mix_at(buf, sig, start_s):
    i0 = int(round(start_s * SR))
    if i0 < 0:
        sig = sig[-i0:]
        i0 = 0
    i1 = min(i0 + len(sig), len(buf))
    if i1 > i0:
        buf[i0:i1] += sig[: i1 - i0]


def main():
    score = load_wav(SRC_WAV)
    if len(score) < N:
        score = np.vstack([score, np.zeros((N - len(score), 2))])
    else:
        score = score[:N].copy()

    # Keep the orchestral score 100% pure — gentle +3dB lift on opening solo violin (0..18.5s)
    t_ax = np.arange(N) / SR
    lift = 1.0 + 0.36 * np.clip((18.8 - t_ax) / 1.5, 0.0, 1.0)
    mix = score * lift[:, None] * 0.96

    # Subtle IMAX sub-weight ONLY on the 4 real orchestral arrivals + silent drop-out breath
    mix_at(mix, synth_warm_sub(2.2, 65, 32, 0.16), 19.00)
    mix_at(mix, synth_warm_sub(2.4, 70, 31, 0.18), 25.00)
    mix_at(mix, synth_warm_sub(2.6, 72, 30, 0.20), 43.00)
    mix_at(mix, synth_warm_sub(3.0, 76, 29, 0.24), 83.00)
    mix_at(mix, synth_warm_sub(3.6, 56, 28, 0.22), 101.25)

    # Silky fade out to silence (104.5 -> 106.0s)
    fo = int(1.5 * SR)
    mix[-fo:] *= (0.5 + 0.5 * np.cos(np.pi * np.linspace(0, 1, fo)))[:, None]

    # Transparent mastering limiter (-0.6 dBFS)
    mix = np.tanh(mix * 1.06)
    peak = np.max(np.abs(mix)) + 1e-9
    mix = mix * (0.933 / peak)

    out_wav = f"{OUT}/master_audio.wav"
    wavfile.write(out_wav, SR, (mix * 32767.0).astype(np.int16))
    print(f"Pure cinema master audio written: {out_wav} ({DUR:.2f}s, peak={np.max(np.abs(mix)):.3f})")

    # Save smooth 24fps musical intensity envelope (for subtle light-halation breathing, NOT sound bars!)
    mono = mix.mean(axis=1)
    hop = SR // FPS
    rms = np.array([np.sqrt(np.mean(mono[i * hop : (i + 1) * hop] ** 2)) for i in range(N_FRAMES)], dtype=np.float32)
    rms /= (np.max(rms) + 1e-9)
    np.savez(f"{OUT}/music_env.npz", rms=rms)


if __name__ == "__main__":
    main()
