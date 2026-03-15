import streamlit as st
import os
from agents.research_agent import ResearchAgent
from agents.content_agent import ContentAgent
from agents.script_agent import ScriptAgent
from agents.tts_agent import TTSAgent

# Page configuration
st.set_page_config(
    page_title="VoiceWeave",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 VoiceWeave")
st.write("Generate research-based scripts with text-to-speech conversion")

# Initialize session state
if "results" not in st.session_state:
    st.session_state.results = None
if "audio_file" not in st.session_state:
    st.session_state.audio_file = None

# Sidebar
with st.sidebar:
    st.header("Settings")
    st.write("Configure your pipeline")

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    query = st.text_input(
        "Enter your query:",
        placeholder="e.g., How does machine learning work?",
        help="Enter a topic you want to research and create a script about"
    )

with col2:
    run_button = st.button("🚀 Run Pipeline", use_container_width=True, key="run_btn")

# Divider
st.divider()

# Run pipeline
if run_button and query:
    with st.spinner("🔄 Processing your request..."):
        try:
            # Create progress placeholder
            progress_placeholder = st.empty()
            
            # Step 1: Research
            with progress_placeholder.container():
                st.info("🔍 Step 1/4: Researching...")
            research_agent = ResearchAgent()
            links = research_agent.run(query)
            st.session_state.links = links
            
            # Step 2: Content extraction
            with progress_placeholder.container():
                st.info(f"📄 Step 2/4: Extracting content from {len(links)} sources...")
            content_agent = ContentAgent()
            content = content_agent.run(links)
            
            # Step 3: Script generation
            with progress_placeholder.container():
                st.info("📝 Step 3/4: Generating script...")
            script_agent = ScriptAgent()
            script = script_agent.run(content, query)
            st.session_state.script = script
            
            # Step 4: Text-to-speech
            with progress_placeholder.container():
                st.info("🎧 Step 4/4: Converting to speech...")
            tts_agent = TTSAgent()
            audio_file = tts_agent.run(script)
            st.session_state.audio_file = audio_file
            
            # Clear progress
            progress_placeholder.empty()
            
            # Success message
            st.success("✅ Pipeline completed successfully!")
            st.session_state.results = {
                "script": script,
                "audio_file": audio_file,
                "links": links,
                "query": query
            }
            
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.write("Please check your API keys in the .env file")

elif run_button and not query:
    st.warning("Please enter a query to continue")

# Display results
if st.session_state.results:
    st.divider()
    st.subheader("📊 Results")
    
    # Create tabs for different result sections
    tab1, tab2, tab3 = st.tabs(["📝 Script", "🎧 Audio", "🔗 Sources"])
    
    with tab1:
        st.subheader("Generated Script")
        st.text_area(
            "Script content:",
            value=st.session_state.results["script"],
            height=400,
            disabled=True
        )
        
        # Download script
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="⬇️ Download Script (TXT)",
                data=st.session_state.results["script"],
                file_name=f"script_{st.session_state.results['query'][:30]}.txt",
                mime="text/plain",
                use_container_width=True
            )
        with col2:
            st.download_button(
                label="⬇️ Download Script (MD)",
                data=f"# {st.session_state.results['query']}\n\n{st.session_state.results['script']}",
                file_name=f"script_{st.session_state.results['query'][:30]}.md",
                mime="text/markdown",
                use_container_width=True
            )
    
    with tab2:
        st.subheader("Audio Output")
        if st.session_state.audio_file and os.path.exists(st.session_state.audio_file):
            st.audio(st.session_state.audio_file)
            st.success(f"✅ Audio saved to: `{st.session_state.audio_file}`")
            
            # Download audio
            with open(st.session_state.audio_file, "rb") as audio:
                st.download_button(
                    label="⬇️ Download Audio (MP3)",
                    data=audio.read(),
                    file_name=f"audio_{st.session_state.results['query'][:30]}.mp3",
                    mime="audio/mpeg",
                    use_container_width=True
                )
        else:
            st.warning("Audio file not found")
    
    with tab3:
        st.subheader(f"Sources ({len(st.session_state.results['links'])})")
        for i, link in enumerate(st.session_state.results["links"], 1):
            st.markdown(f"{i}. [{link}]({link})")
    
    # Clear results button
    st.divider()
    if st.button("🗑️ Clear Results", use_container_width=True):
        st.session_state.results = None
        st.session_state.audio_file = None
        st.rerun()

# Footer
st.divider()
st.caption("🤖 AI Agent Pipeline - Generate scripts from web research automatically")
