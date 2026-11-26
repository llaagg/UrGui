# Universal Interaction Model

A device-independent UI architecture that separates interaction into three layers:

| Layer | Defines | Examples |
| --- | --- | --- |
| Input modalities | How intent is expressed | Keyboard, mouse, touch, voice, gaze, gesture, pen, controller |
| Interaction primitives | What the user does | Select, navigate, activate, command, edit, choose, manipulate, inspect, adjust, feedback, context, delegate |
| Presentation environments | Where interaction happens | TUI, GUI, mobile, AAA games, XR, embedded, web |

**Core principle:** One interaction model, multiple input methods, multiple renderers.

The same operation (`Activate`) can be triggered by Enter, mouse click, touchscreen tap, VR pinch, or voice command.

The architecture separates **what, how, and where**.
