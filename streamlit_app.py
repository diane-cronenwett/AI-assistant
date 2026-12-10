"""Small Talker: a small-talk practice partner.

Run it from the terminal:
    streamlit run streamlit_app.py
"""

import openai
import streamlit as st
import assistant
from dotenv import load_dotenv

# ---------- Part 1: settings ----------
TITLE = "Small Talker"
MAX_MESSAGES = 20  # the most messages one visitor can send in a chat

SCENES = [
    "Start your own",
    "Conference networking",
    "Talking to an executive",
    "Party intro",
    "Coworker at lunch",
    "Job interview",
    "New neighbors",
    "First day at work",
]

load_dotenv()
st.set_page_config(page_title=TITLE, layout="centered")

# ---------- Part 2: the look ----------
# Colors live in .streamlit/config.toml. This adds the fonts and the hero section.
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Lato:ital,wght@0,400;0,700;1,400&family=Libre+Franklin:wght@400;500;600&display=swap');
.stApp p, .stApp li, .stApp input, .stApp textarea { font-family: 'Libre Franklin', sans-serif; }
.st-masthead { display: flex; justify-content: space-between; align-items: baseline; gap: 12px; flex-wrap: wrap;
  border-bottom: 1px solid #1C1A17; padding-bottom: 12px; margin-bottom: 32px; }
.st-wordmark { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 24px; }
.st-tagline { font-size: 14px; color: #5C554A; }
.st-h1 { font-family: 'Lato', sans-serif; font-weight: 700; font-size: clamp(40px, 7vw, 60px);
  line-height: 1.04; letter-spacing: -0.02em; margin: 0 0 24px; color: #1C1A17; }
.st-h1 span { color: #B33A1E; }
.st-quote { text-align: center; max-width: 620px; margin: 0 auto 36px; color: #3F3A32; }
.st-quote i { display: block; font-family: 'Lato', sans-serif; font-size: 20px; line-height: 1.5; margin-bottom: 8px; }
.st-quote b { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 16px; }
.st-cards { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin-bottom: 36px; }
.st-card { background: #FFFDF8; border: 1px solid #1C1A17; border-radius: 10px; padding: 18px;
  font-family: 'Bricolage Grotesque', sans-serif; font-weight: 600; font-size: 20px; line-height: 1.2; color: #2B2118; }
.st-why { display: grid; grid-template-columns: 160px minmax(0, 1fr); gap: 20px; margin-bottom: 32px; }
.st-h2 { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 22px; line-height: 1.2; margin: 0 0 12px; }
@media (max-width: 640px) {
  .st-cards, .st-why { grid-template-columns: 1fr; }
}
/* wider page */
[data-testid="stMainBlockContainer"], [data-testid="stBottomBlockContainer"] { max-width: 1040px; }
[data-testid="stElementContainer"]:has([data-testid="stButtonGroup"]), [data-testid="stButtonGroup"] { width: 100% !important; margin-bottom: 20px; }
/* scene pills: 4 per row, filling the width */
[data-testid="stButtonGroup"] [role="radiogroup"] { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; width: 100% !important; max-width: none !important; }
[data-testid="stButtonGroup"] button { width: 100%; justify-content: center; background: #FFFDF8; color: #1C1A17;
  border: 1.5px solid #1C1A17; border-radius: 999px; padding: 10px 14px; }
[data-testid="stButtonGroup"] button p { font-weight: 600; font-size: 15px; }
[data-testid="stButtonGroup"] button:hover { background: #F3E2DA; border-color: #B33A1E; color: #B33A1E; }
[data-testid="stButtonGroup"] button:first-child { background: #B33A1E; border-color: #B33A1E; color: #FFFDF8; }
[data-testid="stButtonGroup"] button:first-child:hover { background: #8F2E18; color: #FFFDF8; }
/* chat bubbles, text-message style */
[data-testid="stChatMessage"] { width: fit-content; max-width: 75%; background: #FFFDF8; border: 1px solid #E2D9C8;
  border-radius: 20px 20px 20px 6px; padding: 10px 16px; margin: 0 auto 8px 0; gap: 0; }
[data-testid="stChatMessage"] p, [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] { margin: 0 !important; }
[data-testid="stChatMessageAvatarUser"], [data-testid="stChatMessageAvatarAssistant"] { display: none; }
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) { margin: 0 0 8px auto; background: #B33A1E;
  border-color: #B33A1E; border-radius: 20px 20px 6px 20px; }
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) p { color: #FFFDF8; }
@media (max-width: 640px) {
  [data-testid="stButtonGroup"] [role="radiogroup"] { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
</style>

<div class="st-masthead">
  <span class="st-wordmark">Small Talker</span>
  <span class="st-tagline">Small-talk practice, the Carnegie way</span>
</div>
<div class="st-h1" role="heading" aria-level="1">Get into the mind of one of the greats. <span>Dale Carnegie.</span></div>
<div class="st-quote">
  <i>“You can make more friends in two months by becoming interested in other people than you can in two years by trying to get other people interested in you.”</i>
  <b>Dale Carnegie, How to Win Friends and Influence People (1936)</b>
</div>
<div class="st-cards">
  <div class="st-card">Do you freeze up when you meet new people?</div>
  <div class="st-card">Don’t know how to talk to an executive?</div>
  <div class="st-card">Run out of things to say after “I’m doing fine”?</div>
</div>
<div class="st-why">
  <div class="st-h2">Why this exists</div>
  <p style="margin: 0; color: #3F3A32;">Carnegie’s book has been teaching people how to connect for almost a century.
  Reading the advice is easy. Using it when a stranger says hello is the hard part. Small Talker gives you
  a place to rehearse: one quick tip, a short realistic scene, and honest feedback.</p>
</div>
<div class="st-h2">Pick a scene, or bring your own</div>
""",
    unsafe_allow_html=True,
)

# ---------- Part 3: this chat's history ----------
# The model remembers nothing between calls, so the app keeps the whole
# conversation here and sends it every time (assistant.py trims it).
st.session_state.setdefault("messages", [])
st.session_state.setdefault("input_tokens", 0)
st.session_state.setdefault("output_tokens", 0)


def pick_scene():
    """Turn a clicked scene into the user's first message, then clear the pill."""
    choice = st.session_state.scene
    if choice == "Start your own":
        st.session_state.own_hint = True
    elif choice:
        st.session_state.pending_text = f"I want to practice {choice.lower()}."
    st.session_state.scene = None


st.pills("Scenes", SCENES, key="scene", on_change=pick_scene, label_visibility="collapsed")

st.chat_message("assistant").write(
    "Hi! I’m your practice partner. Pick a scene above, or tell me about a "
    "conversation you’d like to get better at."
)
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

if st.session_state.pop("own_hint", False):
    st.chat_message("assistant").write(
        "Great. Describe the situation in the box below: who you’ll be talking to, "
        "where, and what feels hard about it."
    )

cost_box = st.sidebar.empty()


def show_cost():
    """Show what this chat has used so far, in the sidebar."""
    dollars = assistant.estimate_cost(
        st.session_state.input_tokens,
        st.session_state.output_tokens,
    )
    cost_box.caption(
        f"This chat so far: {st.session_state.input_tokens:,} tokens in, "
        f"{st.session_state.output_tokens:,} tokens out. "
        f"About ${dollars:.5f}."
    )


show_cost()

messages_sent = len([m for m in st.session_state.messages if m["role"] == "user"])
if messages_sent >= MAX_MESSAGES:
    st.info("You’ve reached the message limit for this chat. Thanks for trying it out!")
    st.stop()

# ---------- Part 4: the call ----------
typed = st.chat_input("Reply, or describe a situation you want to practice")
user_text = typed or st.session_state.pop("pending_text", None)

if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    st.chat_message("user").write(user_text)

    try:
        if assistant.STREAM_REPLIES:
            usage = {"input_tokens": 0, "output_tokens": 0}
            reply = st.chat_message("assistant").write_stream(
                assistant.stream_reply(st.session_state.messages, usage)
            )
            reply = reply or "(The model sent back an empty reply.)"
        else:
            reply, usage = assistant.get_reply_with_usage(st.session_state.messages)
            st.chat_message("assistant").write(reply)
    except openai.APIError:
        # Every try failed, or the problem is one a retry can't fix. The visitor
        # gets a friendly message. The real error is in the terminal and the log.
        st.session_state.messages.pop()  # forget the message that didn't get a reply
        st.warning("I can’t answer right now. Please send your message again in a minute.")
        st.stop()

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.session_state.input_tokens += usage["input_tokens"]
    st.session_state.output_tokens += usage["output_tokens"]
    show_cost()
