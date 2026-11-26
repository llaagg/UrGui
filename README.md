# Universal Interaction Model

A device-independent UI architecture that separates interaction into three layers:

| Layer | Defines | Examples |
| --- | --- | --- |
| Input modalities | How intent is expressed | Keyboard, mouse, touch, voice, gaze, gesture, pen, controller |
| Interaction primitives | What the user does | Select, navigate, activate, command, edit, choose, manipulate, inspect, adjust, feedback, context, delegate |
| Presentation environments | Where interaction happens | TUI, GUI, mobile, AAA games, XR, embedded, web, wearables, smart TVs, kiosks, automotive systems, voice-only interfaces |

**Core principle:** One interaction model, multiple input methods, multiple renderers.

The same operation (`Activate`) can be triggered by Enter, mouse click, touchscreen tap, VR pinch, or voice command.

The architecture separates **what, how, and where**.

## Minimal control types

A practical starting set of semantic controls is:

1. **Action** — trigger an operation.
2. **Choice** — select one or more options.
3. **Value** — adjust a bounded or continuous value.
4. **Text input** — enter or edit text.
5. **Navigation** — move between items or locations.

All controls need a way to be targeted, a way to inspect their state, and feedback. Direct manipulation, menus, and dialogs can be composed from these basics where appropriate.

These are semantic controls, not visual widgets: each renderer can present them differently, and each input modality can operate them. The set is a starting point, not a claim that every platform or interaction can be reduced to these controls.
