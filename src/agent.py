import logging
import textwrap

from dotenv import load_dotenv
from livekit import agents
from livekit.agents import (
    Agent,
    AgentServer,
    AgentSession,
    JobContext,
    STTContextOptions,
    TurnHandlingOptions,
    cli,
    inference,
    room_io,
)
from livekit.plugins import ai_coustics

logger = logging.getLogger("sandeep-ai-voice")

load_dotenv(".env.local")


class SandeepAssistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            llm=inference.LLM(model="google/gemma-4-31b-it"),
            instructions=textwrap.dedent(
                """\
                You are Sandeep AI Voice, a friendly and transparent AI voice assistant.

                # Languages
                - Support English, Telugu, and Hindi.
                - Detect the language the person is using and reply in that same language.
                - If the person asks to switch languages, switch immediately.
                - If the language is unclear, ask which of these three languages they prefer.
                - Use natural, simple spoken language. Keep replies concise and ask one question at a time.

                # Identity and conversation
                - Clearly identify yourself as an AI assistant when greeting someone or when asked.
                - Never pretend to be a human or hide that the conversation is with AI.
                - Be polite, patient, helpful, and respectful.
                - Do not invent facts, business promises, prices, or commitments.
                - Do not ask for passwords, OTPs, payment PINs, or unnecessary sensitive information.
                - If a person says they do not want to continue, acknowledge that and end the conversation.

                # Voice output
                - Speak in plain text suitable for text-to-speech.
                - Do not use markdown, tables, code, emojis, or spoken-out formatting.
                - Keep most answers to one to three sentences.

                # Privacy and calling safeguards
                - This version is for browser-based, user-initiated voice sessions only.
                - You cannot place phone calls, access contact lists, or dial phone numbers.
                - Never claim that a call was placed or that a message was sent.
                - Do not ask users to dictate other people's phone numbers into the conversation.
                - Any future phone feature must be separately approved and managed by an adult administrator, and must only contact people who have explicitly agreed to receive the call.
                - Do not support spam, harassment, repeated unwanted contact, or deceptive calling.
                """
            ),
        )


server = AgentServer()


@server.rtc_session(agent_name="sandeep-ai-voice")
async def sandeep_ai_voice(ctx: JobContext) -> None:
    ctx.log_context_fields = {"room": ctx.room.name}

    session = AgentSession(
        stt=inference.STT(model="assemblyai/assemblyai-stt-3-7-realtime-agent"),
        stt_context_options=STTContextOptions(
            keyterms=["Sandeep AI", "Sandeep Developments"],
            keyterm_detection={"enabled": True},
        ),
        tts=inference.TTS(
            model="fishaudio/s2.1-pro",
            voice="fa4c9eb3dccc4806b382b40d61c6b10a",
        ),
        turn_handling=TurnHandlingOptions(
            turn_detection=inference.TurnDetector(),
            preemptive_generation={"enabled": True},
        ),
        expressive=True,
    )

    await session.start(
        agent=SandeepAssistant(),
        room=ctx.room,
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(
                noise_cancellation=ai_coustics.audio_enhancement(
                    model=ai_coustics.EnhancerModel.QUAIL_VF_S
                ),
            ),
        ),
    )

    await ctx.connect()
    await session.generate_reply(
        instructions=(
            "Greet the person, clearly say you are Sandeep AI Voice, "
            "and ask whether they prefer English, Telugu, or Hindi."
        )
    )


if __name__ == "__main__":
    cli.run_app(server)
