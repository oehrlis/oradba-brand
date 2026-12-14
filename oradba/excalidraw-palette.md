# OraDBA Excalidraw Color Palette

Quick reference for using OraDBA brand colors in Excalidraw diagrams.

## How to use in Excalidraw

In the Excalidraw color picker, paste these hex values directly into the
"Custom color" field (the hex input at the bottom of the color panel).

## Core Colors

| Role       | Hex       | Use in diagrams                               |
|------------|-----------|-----------------------------------------------|
| Dark Slate | `#1E3446` | Background fills, primary boxes, dark anchors |
| Steel Blue | `#3D6B8A` | Connectors, secondary boxes, borders          |
| Ice Blue   | `#A8C8D8` | Highlight fills, callout backgrounds, arrows  |
| Near White | `#F0F5F8` | Text on dark fills, light area fills          |

## Semantic Colors

| Role     | Hex       | Use in diagrams                       |
|----------|-----------|---------------------------------------|
| Success  | `#00885A` | Compliant, safe, positive states      |
| Warning  | `#EF6C00` | Elevated risk, medium severity        |
| Critical | `#C62828` | Breach, failure, critical findings    |
| Muted    | `#A0B9C8` | Inactive, historical, disabled states |

## Copy-paste color list (Excalidraw sidebar)

```text
#1E3446
#3D6B8A
#A8C8D8
#F0F5F8
#00885A
#EF6C00
#C62828
#A0B9C8
```

## Recommended combinations per element type

| Element           | Stroke    | Fill      | Label text |
|-------------------|-----------|-----------|------------|
| Primary box       | `#1E3446` | `#3D6B8A` | `#F0F5F8`  |
| Secondary box     | `#3D6B8A` | `#A8C8D8` | `#1E3446`  |
| Callout / note    | `#3D6B8A` | `#F0F5F8` | `#1E3446`  |
| Arrow / connector | `#3D6B8A` | -         | `#1E3446`  |
| Success state     | `#00885A` | `#00885A` | `#FFFFFF`  |
| Warning state     | `#EF6C00` | `#EF6C00` | `#FFFFFF`  |
| Critical state    | `#C62828` | `#C62828` | `#FFFFFF`  |
| Dark header       | `#1E3446` | `#1E3446` | `#F0F5F8`  |

## Mermaid classDefs (same palette, for reference)

```mermaid
classDef primary   fill:#3D6B8A,stroke:#1E3446,color:#F0F5F8,font-weight:bold
classDef dark      fill:#1E3446,stroke:#3D6B8A,color:#F0F5F8,font-weight:bold
classDef light     fill:#A8C8D8,stroke:#3D6B8A,color:#1E3446
classDef subtle    fill:#F0F5F8,stroke:#A8C8D8,color:#1E3446
classDef success   fill:#00885A,stroke:#000000,color:#FFFFFF,font-weight:bold
classDef warning   fill:#EF6C00,stroke:#000000,color:#FFFFFF,font-weight:bold
classDef critical  fill:#C62828,stroke:#000000,color:#FFFFFF,font-weight:bold
classDef muted     fill:#A0B9C8,stroke:#3D6B8A,color:#FFFFFF
```

## Library file

`oradba/oradba.excalidrawlib` holds the combinations above as ready-made library items. Import: in Excalidraw open
the Library panel, choose Open, and pick the file. Every box carries a bound, centred label (Excalifont, 20 px).

Items: Primary box, Secondary box, Callout / note, Success state, Warning state, Critical state, Dark header,
Muted / inactive box (dashed, Muted stroke), Arrow / connector.
