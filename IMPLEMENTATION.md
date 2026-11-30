# Implementation Architecture

**Status:** Proposed architecture, not an implementation or part of the standard. The [standard](./STANDARD.md) describes the model; the [protocol](./PROTOCOL.md) describes interaction concepts. Implementations provide the components that put them into practice.

## Implementation components

### Generators

Generators convert application data structures or definitions into artifacts consumed by renderers. For example, a C# generator could produce an entity schema from a class. A build-time generator could use a schema, UI definition, and platform configuration to produce renderer code and data bindings for a constrained device.

Generating from C++ structures requires explicit field registration or suitable tooling; arbitrary fields cannot generally be discovered through reflection. Generation is optional for applications that supply definitions directly.

### Renderers

A renderer maps semantic controls to a platform's widgets or equivalent presentations. It presents current state, captures user intent, and communicates changes and actions through a binding. A dynamic renderer reads definitions at runtime; an ahead-of-time renderer uses generated artifacts.

Each renderer must account for its platform's capabilities. Unsupported definitions should produce explicit errors rather than being silently ignored.

Schema metadata can express field constraints independently of UI metadata that suggests a presentation. Renderers may fall back from an unsupported optional presentation hint to a suitable alternative, with a visible notice; they must not silently discard unsupported constraints. Application logic remains responsible for validating changes.

### Bindings

Bindings connect renderer controls to entity values and application actions. They translate user intent into change or invoke requests and return state and results to the renderer. Bindings may use in-process calls or a transport adapter; neither a specific language nor a remote service is required.

```text
Application structures → optional generator → schema / bindings
Schema + UI definition + payload → renderer ↔ bindings ↔ application logic
```

The interaction concepts are described in [PROTOCOL.md](./PROTOCOL.md); their wire format and remote transport are not yet specified.

## Initial proof of concept

Demonstrate the architecture with one `Settings` entity, as illustrated in [STANDARD.md](./STANDARD.md):

- Use the same schema, UI definition, and initial payload in web and terminal renderers.
- Support boolean, integer, and text values, a `save` action, and a root container.
- Bind both renderers to equivalent in-process application logic.
- Show current state, successful action feedback, and explicit validation or unbound-action errors.

This proves only the selected case, not universal platform compatibility. A generator is not required for the first experiment. Nested entities, lists, other value types, media, remote transports, and ahead-of-time generation are follow-up work.

## Suggested sequence

1. Choose implementation languages and a way to share the example definitions.
2. Implement the supported subset of the model and local bindings.
3. Implement the web and terminal renderers against those bindings.
4. Run both renderers with the same definitions and equivalent example behavior.
5. Record gaps discovered before extending the model or choosing a remote protocol.

## Verification

- Both renderers use the same schema and UI definition and show the initial values.
- A valid value change is reflected in the authoritative state; an invalid change reports an error without changing that state.
- Invoking `save` runs the bound behavior and gives feedback; an unbound action reports an error.
- Keyboard interaction and accessible labels or equivalent terminal descriptions are available.
- Unsupported definitions fail visibly rather than being silently ignored.

## Later experiments

Nested entities and lists, platform capability handling, media references, remote transport adapters, and build-time generation for constrained devices such as Arduino need separate designs and tests. List-to-container mapping does not require rendering every item or prescribe iteration.

Since JSONP executes code, any implementation loading it must trust its source. A JSON representation can be used internally after loading.
