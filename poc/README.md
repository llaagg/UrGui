# Attachable Renderers: PoC Specification

**Status:** Proposed experiment, not an implemented or finalized standard.

## Goal

Run one compiled C# application and attach different renderers without recompiling or changing its business logic. Both renderers must operate on the **same running entity**, not separate copies.

The first experiment uses a web renderer and a terminal renderer. A watch, mobile application, Unity, or Teams adapter could later use the same boundary, but is not part of this PoC.

## Scope

- One C# host exposes a single `Settings` entity and its registered `save` action.
- Renderers discover the schema, UI definition, and current state after connecting.
- Renderers support a root container, boolean, integer, and text values, and an action.
- Changes and actions are handled by the host; accepted changes are broadcast to all connected renderers.
- Renderers can connect, disconnect, and reconnect while the host continues running.

The application must explicitly integrate the PoC host and register its entity and actions. Attaching to an arbitrary existing executable without integration is not a goal.

## Proposed architecture

```text
                  Compiled C# application
              Settings instance + save behavior
                              ↕
                   UrGui host and bindings
                              ↕
                  Local WebSocket endpoint
                        ↙           ↘
                  Web renderer    TUI renderer
```

The host owns the authoritative entity state. The renderers are separate clients and do not implement business logic. Starting another renderer must not restart the host.

For this experiment, use a WebSocket endpoint bound to loopback and JSON messages. This is a **PoC transport and encoding**, not a requirement for the general protocol. Remote devices require separate security and deployment design; do not expose this unauthenticated endpoint to a network.

## Example application

The application registers one instance, identified as `settings`:

| Member | C# type | Initial value | Behavior |
| --- | --- | --- | --- |
| `enabled` | `bool` | `true` | Editable |
| `volume` | `int` | `50` | Accept values from 0 to 100 |
| `name` | `string` | `My settings` | Editable |
| `save` | Action | — | Execute registered demo behavior and report a result |

The volume constraint belongs to application behavior, not the core type mapping. The `save` implementation may be a demonstrable in-memory action; it must not claim durable persistence unless it actually persists data.

The host supplies a schema and UI definition equivalent to the [standard's example](../STANDARD.md#7-illustrative-example), using plain JSON for this experiment. It may construct these from explicit registration or load them from local files. JSONP execution and automatic reflection-based generation are not required.

## Connection and messages

The following is a concrete starting contract for the PoC, not the general protocol. Each WebSocket text message contains one JSON object. The host processes requests in a single serialized order.

### Attach

After a connection is established, the host sends an `attached` message containing:

- `entity`: the instance ID (`settings`).
- `schema`: the entity schema.
- `ui`: the UI definition.
- `state`: the full current payload.
- `revision`: a non-negative integer, incremented after each accepted change that changes state.

The web and TUI renderers consume the same schema and UI definition. Reconnection receives a fresh `attached` snapshot; no replay is required.

### Change

The renderer sends a request with a connection-unique `requestId`, the entity ID, field name, proposed value, and last observed revision:

```json
{"type":"change","requestId":"1","entity":"settings","field":"volume","value":75,"expectedRevision":0}
```

The host validates the entity, field, value type, application rules, and revision before changing state. On an accepted state change, it increments the revision and broadcasts a full snapshot to every connected renderer, including the sender:

```json
{"type":"state","entity":"settings","revision":1,"state":{"enabled":true,"volume":75,"name":"My settings"}}
```

The host then sends a `result` to the requester. A no-op change succeeds without incrementing the revision or broadcasting. A rejected change leaves state unchanged and returns an error. For a stale revision, the host also sends the requester the current state; the renderer displays it and does not retry the edit automatically.

### Invoke

The renderer requests an action:

```json
{"type":"invoke","requestId":"2","entity":"settings","action":"save"}
```

The host executes the registered behavior and returns a result. An unknown or unbound action returns an error. If the behavior changes entity state, the host increments the revision and broadcasts a full snapshot before returning the result. Action arguments, cancellation, and long-running progress are out of scope.

### Results and errors

Each valid request receives exactly one result on its originating connection. For example:

```json
{"type":"result","requestId":"1","ok":true}
{"type":"result","requestId":"2","ok":false,"error":{"code":"unbound_action","message":"Save is not bound."}}
```

Errors must be visible to the user. Define error codes for invalid messages, unknown targets, type or validation failures, stale revisions, unbound actions, and execution failures. Do not expose exception details to clients. If a message cannot be parsed or lacks a usable request ID, send an uncorrelated error; do not change state.

No automatic request retry is specified. If the connection drops before a result arrives, the renderer must report the outcome as unknown, reconnect, and obtain current state rather than silently repeating an action.

## Renderer behavior

- Present controls from the supplied definition, not hard-coded copies of the example UI.
- Label every input and action; support keyboard operation in both renderers.
- Send a change or invoke request for user intent and show results and errors.
- Replace displayed values with authoritative snapshots, including updates from other clients.
- Detect unsupported controls or field types and report them explicitly.
- Show disconnection and reconnection status; do not report an unconfirmed request as successful.

The terminal UI may use keyboard controls instead of visual widgets. Platform styling is not an acceptance criterion.

## Acceptance tests

1. Start the C# host once, then attach both renderers independently; each shows the same initial state.
2. Change `volume` in one renderer; both display `75` after the host accepts it. Repeat in the other direction.
3. Submit an invalid volume or wrong type; both retain the prior authoritative state, and the requester shows an error.
4. Submit a change with a stale revision; it is rejected and the requester receives current state.
5. Invoke `save` and observe actual demo behavior and feedback. An unbound action returns an error.
6. Disconnect one renderer, change state in the other, then reconnect; the first displays the latest snapshot without restarting the host.
7. Malformed requests and unsupported definitions fail visibly; neither silently changes state.
8. Run both renderers using only the supplied definitions and verify keyboard access and labels.

## Deferred decisions

Nested entities and lists, concurrent editing beyond revision rejection, action arguments, schema evolution, binary/media, persistence, authentication, remote connections, alternative transports, and ahead-of-time generation are not covered. The PoC does not establish a stable cross-platform protocol or a public API.
