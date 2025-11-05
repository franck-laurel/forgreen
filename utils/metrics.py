# utils/metrics.py
import time, psutil
from codecarbon import EmissionsTracker

def measure_once(fn, label="infer"):
    """
    Exécute fn() et retourne (resultat, metrics_dict)
    Mesures : latence (ms), énergie (Wh), delta RSS (MiB)
    """
    proc = psutil.Process()
    rss_before = proc.memory_info().rss

    t0 = time.perf_counter_ns()
    tracker = EmissionsTracker(
        measure_power_secs=0.1,   # échantillonnage
        log_level="error",
        save_to_file=False
    )
    tracker.start()
    out = fn()
    energy_Wh = tracker.stop() or 0.0
    t1 = time.perf_counter_ns()

    rss_after = proc.memory_info().rss
    return out, {
        "latency_ms": (t1 - t0) / 1e6,
        "energy_Wh": float(energy_Wh),
        "rss_MiB": (rss_after - rss_before) / (1024 * 1024)
    }
