# Universal Interaction Model: Draft Standard

**Status:** Conceptual draft. This document records the agreed model; it does not yet define an interoperable wire protocol or complete serialization format.

## 1. Purpose

The Universal Interaction Model separates user intent, input modalities, and presentation environments. An entity and its UI definition can be presented by different renderers and operated through different inputs.

In this draft, **must** describes a rule of the model; **may** describes an allowed choice.

## 2. Model

The model separates:

- **Entity schema:** defines an entity's fields, their types, and its actions.
- **Payload:** supplies the entity's current values.
- **UI definition:** describes the controls used to present the entity.
- **Behavior:** optional application logic bound to changes or actions.

The entity schema is represented as JSON, delivered as JSONP where appropriate. The payload and UI definition are represented as JSON. JSONP is a JavaScript callback wrapper, not a type system; loading it executes code from its source and requires trust in that source.

The schema and UI definition describe the interface independently of the behavior implementation. An action can be declared without an implementation.

## 3. Entity types

An entity contains named fields and may declare actions. The base field types are:

| Type | Meaning |
| --- | --- |
| Boolean | A true or false value |
| Integer | An integral number |
| Decimal | A decimal number |
| Text | A string |
| Entity | A nested set of fields and actions |
| List | A collection of values or entities |

This draft does not define nullability, numeric ranges or precision, type references, or the complete representation of nested schemas.

## 4. Controls

The model defines three semantic control types:

| Control | Purpose |
| --- | --- |
| Value | Read or change a value |
| Action | Invoke an operation |
| Container | Compose controls |

A control describes a device-independent concept. A widget is a platform-specific presentation of a control. For example, a value control may be presented as a numeric input or a voice prompt.

### Metadata for richer controls

Metadata can enrich the model without adding a semantic control type for every widget:

- **Schema metadata** describes the meaning and permitted values of a field, such as a minimum and maximum or a set of allowed choices. These constraints apply regardless of the renderer; application logic must validate changes.
- **UI metadata** suggests a presentation, such as a slider, dropdown, or multiline text input. A presentation hint does not change the field's type or validation rules.

For example, a volume field could declare an integer range of 0–100 in its schema, while its UI control suggests a slider. Another renderer could present the same field as a numeric input or a spoken question. A field with a fixed set of choices could similarly be presented as a dropdown.

Presentation hints are optional: if a renderer cannot use one, it may use another suitable presentation and should make the fallback visible. A renderer must not silently ignore unsupported constraints or claim that a value is valid without the application logic's confirmation. The metadata vocabulary, serialization, constraint combinations, dynamic choices, and rules for required presentations remain to be defined.

## 5. Default mapping

Starting from the root entity, members map to controls as follows:

| Entity member | Default control |
| --- | --- |
| Boolean, integer, decimal, text | Value |
| Entity | Container |
| List | Container |
| Action | Action |

The UI definition must have a root container. Containers may contain other containers and controls, recursively. A list maps to a container; this mapping does not prescribe iteration, rendering all items, or a particular way to access them.

## 6. Rendering

A renderer presents controls using the available capabilities of its environment. A single control may have different presentations on different platforms. Controls need a way to be targeted, their state inspected, and feedback presented.

Two approaches are allowed:

- **Dynamic:** a runtime renderer reads the schema, UI definition, and payload and constructs the interface.
- **Ahead-of-time:** a build-time generator uses data structures, the UI definition, and any required platform configuration to produce bindings and renderer code. Values and interactions remain dynamic; changes to generated structure or design require regeneration and rebuilding.

Neither approach guarantees that every platform supports every presentation. This draft does not establish a conformance test or require any specific widget.

## 7. Illustrative example

The following syntax illustrates the model; it is not yet a complete normative serialization format.

Entity schema delivered as JSONP:

```javascript
registerEntity({
  "name": "Settings",
  "fields": {
    "enabled": { "type": "boolean" },
    "volume": { "type": "integer" },
    "name": { "type": "text" }
  },
  "actions": ["save"]
});
```

Payload:

```json
{
  "enabled": true,
  "volume": 50,
  "name": "My settings"
}
```

UI definition:

```json
{
  "entity": "Settings",
  "control": "container",
  "children": [
    { "field": "enabled", "control": "value" },
    { "field": "volume", "control": "value" },
    { "field": "name", "control": "value" },
    { "action": "save", "control": "action" }
  ]
}
```

The action is declared but not implemented. A renderer may present `enabled` as a checkbox, a toggle, or a spoken question.

## 8. Outside this draft

The [interaction protocol](./PROTOCOL.md) is a separate conceptual draft. Transport, error handling, security, serialization details, and renderer conformance remain to be specified. This draft does not claim that its form-oriented control set covers every possible interaction or establishes Turing completeness.

## 9. Media considerations

These are open questions, not established extensions to the core model:

- **Binary images:** The model has no binary field type. Image data could be encoded in a JSON payload or stored separately, but neither approach is specified.
- **Video streams:** A stream is ongoing, time-based data. Its delivery and playback are outside the current entity model and interaction protocol.
- **External references:** An entity could contain a text reference to media held elsewhere, but the meaning, resolution, access control, and lifecycle of such references are not defined.

The renderer or application logic may handle media separately, but this draft does not specify how a renderer discovers or presents it.
