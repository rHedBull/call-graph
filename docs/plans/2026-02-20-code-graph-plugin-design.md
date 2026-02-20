# Code Graph Plugin Design

## Problem

With AI-assisted coding, large codebases change fast. Developers need up-to-date visual documentation to understand architecture, data flow, and function relationships. This plugin generates those docs on demand.

## Output

Three files generated to `docs/architecture/` in the target project:

1. **`architecture-overview.md`** - Mermaid diagram showing architectural layers and connections
2. **`data-flow.md`** - Mermaid sequence diagrams for key operations
3. **`call-graph.html`** - Interactive Cytoscape.js viewer for function call graph (self-contained, no build step)

## Plugin Structure

```
code-graph/
  plugin.json
  commands/
    generate-docs.md       # /generate-docs slash command
  skills/
    generating-docs/
      SKILL.md             # How to analyze codebases and generate docs
      html-viewer.html     # Cytoscape.js template for call graph
  agents/
    code-explorer.md       # Subagent for parallel analysis
```

## Workflow

1. User invokes `/generate-docs`
2. Command asks: full project or specific area?
3. Claude dispatches `code-explorer` agents in parallel (one per doc type)
4. Each agent analyzes codebase and writes its output file
5. Call graph agent generates JSON graph data embedded in HTML viewer

## Target Languages

Python + TypeScript/JavaScript (full-stack projects)

## Interactive Call Graph

- Cytoscape.js from CDN, zero build step
- Nodes = functions/methods, grouped by module
- Edges = function calls
- Click clusters to expand/collapse
- Search bar, zoom/pan

## Scope

- Architecture overview (layers, dependencies)
- Data flow (sequence diagrams for key operations)
- Function call graph (interactive HTML)
- No API reference docs (deferred)
