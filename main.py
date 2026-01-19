import warnings
warnings.filterwarnings('ignore')

from utils.db import get_conn, insert_log, insert_session
from core.log_parser import parse_log
from core.session_builder import update_session
from core.context_engine import context_key
from ml.lstm_predictor import train, predict
from ml.anomaly_detector import anomaly
from ml.trust_agent import update as trust_update
from ml.drift_monitor import add, drifted
from ml.retrainer import retrain
from ml.security_detector import security_alert
from ml.energy_forecaster import energy
from ml.profile_clustering import cluster_profiles
from reasoning.preference_memory import update as pref_update, get as pref_get
from reasoning.conflict_resolver import resolve
from reasoning.routine_generator import generate

history = {}
conn = get_conn()

with open("data/sample_logs.txt") as f:
    for line in f:
        log = parse_log(line)
        insert_log(conn, log)  # Insert every log

        session = update_session(log)

        if security_alert(log["timestamp"], log["board_id"]):
            print("SECURITY ALERT:", log["board_id"], log["switch_id"])

        if session:
            insert_session(conn, session)

            key = context_key(session["board_id"], session["switch_id"])
            history.setdefault(key, []).append(session["duration"])

            if len(history[key]) > 10:
                train(key, history[key])

            pred = predict(key, history[key])
            is_anomaly = anomaly(session["duration"], pred)
            trust = trust_update(key, not is_anomaly)
            add(1 if is_anomaly else 0)

            if drifted():
                retrain(key, history[key])

            energy_usage = energy(session["duration"], session["switch_id"])
            print(key, "duration:", session["duration"],
                  "pred:", pred,
                  "anomaly:", is_anomaly,
                  "trust:", trust,
                  "energy (Wh):", energy_usage)

            if len(set(history[key])) >= 2:
                clusters = cluster_profiles(history[key])
                if clusters:
                    print(key, "clusters:", clusters)
            else:
                print(key, "clusters: skipped (no variance)")
                
            pref_update(session["board_id"], {'usage_level': session["duration"] // 60})

unique_boards = set(int(key.split(':')[0]) for key in history.keys())

for board in unique_boards:
    prefs = pref_get(board)
    if prefs:
        resolved = resolve(prefs)
        print(f"Resolved preference for board {board}: {resolved}")

    routine = generate(board)
    print(routine)

conn.close()
