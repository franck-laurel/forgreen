# utils/metrics.py
import time
import psutil
import threading
from codecarbon import EmissionsTracker

# Lock global pour éviter les mesures simultanées
_measurement_lock = threading.Lock()

def measure_once(fn, label="infer"):
    """
    Exécute fn() et retourne (resultat, metrics_dict)
    Mesures : latence (ms), énergie (Wh), delta RSS (MiB)
    Thread-safe avec lock pour éviter conflits CodeCarbon
    """
    # Acquérir le lock pour mesurer une seule fois à la fois
    with _measurement_lock:
        proc = psutil.Process()
        rss_before = proc.memory_info().rss

        t0 = time.perf_counter_ns()
        tracker = EmissionsTracker(
            measure_power_secs=0.1,
            log_level="error",
            save_to_file=False,
            tracking_mode="process"  # Mesure uniquement ce processus
        )
        
        try:
            tracker.start()
            out = fn()
            energy_Wh = tracker.stop() or 0.0
        except Exception as e:
            # S'assurer que le tracker est arrêté même en cas d'erreur
            try:
                tracker.stop()
            except:
                pass
            raise e
        
        t1 = time.perf_counter_ns()

        rss_after = proc.memory_info().rss
        return out, {
            "latency_ms": round((t1 - t0) / 1e6, 2),
            "energy_Wh": round(float(energy_Wh), 6),
            "rss_MiB": round((rss_after - rss_before) / (1024 * 1024), 2)
        }