from pathlib import Path
import json
import pandas as pd
import streamlit as st

st.set_page_config(page_title="GESTUREX AI Dashboard",page_icon="🖐️",layout="wide")
st.title("GESTUREX AI | Session Dashboard")
st.caption("Local metrics written by the desktop webcam application. Dashboard does not open another camera.")
path=Path("outputs/session_metrics.jsonl")
if not path.exists():
    st.info("No metrics yet. Start the app with python run.py, then refresh.")
else:
    rows=[]
    for line in path.read_text(encoding="utf-8").splitlines()[-500:]:
        try: rows.append(json.loads(line))
        except json.JSONDecodeError: pass
    if rows:
        df=pd.DataFrame(rows); a,b,c,d=st.columns(4)
        a.metric("Latest FPS",f"{df.fps.iloc[-1]:.1f}"); b.metric("Hands",int(df.hands.iloc[-1]))
        c.metric("Gesture",str(df.gesture.iloc[-1])); d.metric("Mode",str(df["mode"].iloc[-1]))
        st.subheader("FPS history"); st.line_chart(df.set_index("time")["fps"])
        st.subheader("Gesture distribution"); st.bar_chart(df["gesture"].value_counts())
        st.subheader("Recent frames"); st.dataframe(df.tail(30),use_container_width=True)
