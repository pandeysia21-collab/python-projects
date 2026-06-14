import streamlit as st
import  time
import winsound

def  beep(frequency, duration):
 winsound.Beep(1000, 1000)

def countdown(t,phase):
    placeholder = st.empty()

    while t:
        min, secs = divmod(t, 60)

        timer = f"{min:02d}:{secs:02d}"
        placeholder.markdown(f"### {phase} ⏰ : {timer}")

        if t== 10:
            beep(1000, 1000)

        time.sleep(1)
        t -= 1
    placeholder.markdown(f"## {phase} OVER!")
    beep(1000, 1000)


def run_timer(study_time, break_time,cycles):
    for cycle in range(1,cycles+1):
        st.success(f"CYCLE {cycle}: STUDY FOR {study_time} MINUTES")
        countdown(study_time*60, "STUDY TIME")

        st.warning("STUDY FINIISHED! TAKE A BREAK.")
        countdown(break_time*60, "BREAK TIME")

        st.info("BREAK FINISHED! BACK TO STUDY.")

        st.balloons()
        st.success("ALL CYCLE ARE COMPLETED. GREAT WORK👍")


st.title("📚STUDY- BREAK TIMER WITH ALARM⏰")
study_time = st.number_input("ENTER STUDY TIME (MINUTES): ", min_value=1, value=1)
break_time = st.number_input("ENTER BREAK TIME (MINUTES): ", min_value=1, value=1)
cycles = st.number_input("ENTER NUBER OF CYCLES: ", min_value=1, value=1)

if st.button("START TIMER"):
    run_timer(study_time,break_time,cycles)