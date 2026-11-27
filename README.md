<img src="./art/icon.png" alt="UrGui icon" width="96">

# Universal Interaction Model

See [STANDARD.md](./STANDARD.md) for the draft standard, [PROTOCOL.md](./PROTOCOL.md) for the conceptual interaction protocol, and [IMPLEMENTATION.md](./IMPLEMENTATION.md) for the proposed implementation architecture.

The [PoC specification](./poc/README.md) explores attaching web and terminal renderers to one running C# application.

**Known gaps:** The model does not yet specify how to represent binary images, video streams, or references to external media. These and other open questions are recorded in the [standard's media considerations](./STANDARD.md#9-media-considerations) and [outside-this-draft section](./STANDARD.md#8-outside-this-draft).

A device-independent UI architecture that separates interaction into three layers:

| Layer | Defines | Examples |
| --- | --- | --- |
| Input modalities | How intent is expressed | Keyboard, mouse, touch, voice, gaze, gesture, pen, controller |
| Interaction primitives | What the user does | Select, navigate, activate, command, edit, choose, manipulate, inspect, adjust, feedback, context, delegate |
| Presentation environments | Where interaction happens | TUI (including Bash or PowerShell-based renderers), GUI, mobile, AAA games, XR, embedded (including Arduino), web, wearables, smart TVs, kiosks, automotive systems, voice-only interfaces, Microsoft Teams |

**Core principle:** One interaction model, multiple input methods, multiple renderers.

The same operation (`Activate`) can be triggered by Enter, mouse click, touchscreen tap, VR pinch, or voice command.

The architecture separates **what, how, and where**.

## Example widget mappings

| Control | Value type | Web / desktop / mobile / TUI | Wearables / TV / games | XR | Embedded / automotive | Voice |
| --- | --- | --- | --- | --- | --- | --- |
| Value | Boolean | Checkbox or toggle | Toggle | Spatial toggle | Switch | Yes/no question |
| Value | Integer or decimal | Numeric input | Numeric input or stepper | Numeric input | Numeric input, dial, or rotary encoder | Spoken number |
| Value | Text | Text input | Text entry | Text entry | Text entry, if available | Dictation |
| Action | — | Button | Button | Spatial button | Physical or on-screen button | Spoken command |
| Container | Entity or list | Field group or panel | Field group or panel | Spatial panel | Group or panel, if available | Group of prompts |

These are illustrative presentations, not guaranteed native widgets or a requirement to render list items. Actual availability depends on the platform and device; voice presentations use prompts rather than visual widgets. An Arduino renderer may need build-time generation from the JSON definition and is limited by its board's memory and input/output hardware.

Microsoft Teams could present controls using Adaptive Cards, with an adapter forwarding submitted values and actions to application logic. Card capabilities and host support limit which interactions can be represented.

Bash and PowerShell can implement terminal renderers as separate processes. Their connection to application logic would require a defined process communication protocol.

![Concept art showing the same controls across graphical, terminal, XR, embedded, and voice interfaces](./art/Concept.png)
