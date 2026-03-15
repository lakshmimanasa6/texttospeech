from agents.research_agent import ResearchAgent
from agents.content_agent import ContentAgent
from agents.script_agent import ScriptAgent
from agents.tts_agent import TTSAgent


def main():
    print("🤖 VoiceWeave Started")

    query = input("Enter your query: ")

    # Initialize agents
    research_agent = ResearchAgent()
    content_agent = ContentAgent()
    script_agent = ScriptAgent()
    tts_agent = TTSAgent()

    # Step 1: Research
    links = research_agent.run(query)
    print(f"🔗 Found {len(links)} links")

    # Step 2: Content extraction
    content = content_agent.run(links)

    # Step 3: Script generation
    script = script_agent.run(content, query)
    print("📝 Script generated")

    # Step 4: Text-to-speech
    audio_file = tts_agent.run(script)
    print(f"🎧 Audio generated: {audio_file}")


if __name__ == "__main__":
    main()
