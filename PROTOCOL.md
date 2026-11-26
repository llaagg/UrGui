# Interaction Protocol: Conceptual Draft

**Status:** Proposal, not an interoperable wire specification. This document describes the intended exchange between a renderer and application logic using the model in [STANDARD.md](./STANDARD.md).

## Participants

- **Renderer:** presents an entity and sends user intent.
- **Application logic:** processes requests and supplies state and results.

The renderer needs an entity schema, UI definition, and current payload. How these are obtained is not yet specified. Behavior bindings are optional; an unbound action must not be reported as successfully executed.

## Operations

| Direction | Operation | Purpose |
| --- | --- | --- |
| Renderer → logic | Change | Propose a value for a field |
| Renderer → logic | Invoke | Request an entity action |
| Logic → renderer | Result | Report success or an error for a request |
| Logic → renderer | State | Supply current or updated entity values |

Requests identify the entity instance and target field or action. Results identify the request they answer. A change is a proposal: application logic can validate and reject it. A successful result does not by itself specify the resulting state; the renderer needs a state update to display authoritative values.

The renderer should surface errors and preserve a way for the user to inspect state and receive feedback. The protocol does not dictate how errors or state appear on a particular platform.

## Example exchange

The notation below is illustrative; it does not prescribe JSON as a message format or define field paths.

```text
Renderer → logic: Change(request=1, entity=settings, field=volume, value=75)
Logic → renderer: State(entity=settings, volume=75)
Logic → renderer: Result(request=1, success)

Renderer → logic: Invoke(request=2, entity=settings, action=save)
Logic → renderer: Result(request=2, error="Action not bound")
```

## Transport and implementation

The operations are independent of their transport and encoding. They could be implemented as in-process calls or carried by a transport adapter such as a local socket or MQTT. Schema and UI definitions in JSON do not require interaction messages to use JSON.

This draft does not define message framing, serialization, entity or field addressing, subscriptions, initial-state retrieval, concurrency, ordering, retries, authentication, or authorization. These must be specified before independently developed implementations can interoperate.
