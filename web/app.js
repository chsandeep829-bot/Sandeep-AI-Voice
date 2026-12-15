import { Room, RoomEvent, Track } from "https://cdn.jsdelivr.net/npm/livekit-client/+esm";

const statusPill = document.querySelector("#connection-status");
const voiceState = document.querySelector("#voice-state");
const voiceHelp = document.querySelector("#voice-help");
const orb = document.querySelector("#voice-orb");
const startButton = document.querySelector("#start-button");
const endButton = document.querySelector("#end-button");
const transcript = document.querySelector("#transcript");

let room = null;

function setStatus(status, message) {
  statusPill.textContent = status;
  voiceState.textContent = message;
  statusPill.dataset.state = status.toLowerCase();
}

function addTranscript(label, message) {
  const empty = transcript.querySelector(".empty-state");
  if (empty) empty.remove();
  const item = document.createElement("p");
  item.className = "transcript-line";
  const speaker = document.createElement("strong");
  speaker.textContent = label + ": ";
  const content = document.createElement("span");
  content.textContent = message;
  item.append(speaker, content);
  transcript.append(item);
  transcript.scrollTop = transcript.scrollHeight;
}

function makeRoomName() {
  return "sandeep-web-" + crypto.randomUUID().slice(0, 8);
}

async function startSession() {
  startButton.disabled = true;
  setStatus("Connecting", "Connecting to Sandeep AI...");
  voiceHelp.textContent = "Please allow microphone access if prompted.";

  try {
    const response = await fetch("/api/token", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        room_name: makeRoomName(),
        display_name: "Browser Guest",
      }),
    });

    if (!response.ok) {
      const detail = await response.json().catch(() => ({}));
      throw new Error(detail.detail || "Could not get a session token. Check the backend setup.");
    }

    const data = await response.json();
    room = new Room({ adaptiveStream: true, dynacast: true });

    room.on(RoomEvent.TrackSubscribed, (track, publication, participant) => {
      if (track.kind === Track.Kind.Audio) {
        const element = track.attach();
        element.autoplay = true;
        document.body.appendChild(element);
      }
    });

    room.on(RoomEvent.TrackUnsubscribed, (track) => {
      track.detach().forEach((element) => element.remove());
    });

    room.on(RoomEvent.Disconnected, () => {
      setStatus("Offline", "Session ended");
      orb.classList.remove("active");
      startButton.disabled = false;
      endButton.disabled = true;
      room = null;
    });

    room.on(RoomEvent.DataReceived, (payload) => {
      try {
        const message = JSON.parse(new TextDecoder().decode(payload));
        if (message.type === "transcription" && message.text) {
          addTranscript(message.role === "assistant" ? "Sandeep AI" : "You", message.text);
        }
      } catch {
        // Ignore non-JSON data packets.
      }
    });

    await room.connect(data.server_url, data.participant_token);
    await room.localParticipant.setMicrophoneEnabled(true);

    setStatus("Connected", "Listening — speak naturally");
    voiceHelp.textContent = "You can speak in English, Telugu, or Hindi.";
    orb.classList.add("active");
    endButton.disabled = false;
  } catch (error) {
    console.error(error);
    setStatus("Offline", "Could not start the voice session");
    voiceHelp.textContent = error.message;
    startButton.disabled = false;
    if (room) {
      await room.disconnect().catch(() => {});
      room = null;
    }
  }
}

async function endSession() {
  endButton.disabled = true;
  if (room) await room.disconnect();
}

startButton.addEventListener("click", startSession);
endButton.addEventListener("click", endSession);
