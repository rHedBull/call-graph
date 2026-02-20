---
name: generate-docs
description: Generate visual architecture documentation for the current codebase - architecture diagrams, data flow, and interactive call graphs
arguments:
  - name: scope
    description: "Optional: 'full' for entire project, or a path/module name to document a specific area"
    required: false
---

# Generate Architecture Documentation

You are generating visual architecture documentation for this codebase. Use the `code-graph:generating-docs` skill for detailed analysis guidance.

## Setup

1. Create `docs/architecture/` directory if it doesn't exist
2. Determine scope:
   - If `{{scope}}` is provided, focus analysis on that area
   - If no scope given, ask the user: "Generate docs for the full project, or a specific area? (e.g., `backend`, `src/api`, a module name)"

## Generation Steps

Generate these three documents by analyzing the codebase thoroughly. For each document, read the actual source files - do NOT guess or hallucinate structure.

### 1. Architecture Overview (`docs/architecture/architecture-overview.md`)

Analyze the codebase to identify:
- Top-level directory structure and what each area does
- Architectural layers (API/routes, services/business logic, data/models, infrastructure/config)
- Key dependencies between layers
- External services and integrations

Output a Mermaid diagram showing layers and their connections, plus brief prose descriptions.

### 2. Data Flow (`docs/architecture/data-flow.md`)

Identify the 3-5 most important operations in the codebase (e.g., user authentication, main data pipeline, API request lifecycle) and create Mermaid sequence diagrams showing:
- Which components participate
- The order of calls
- Data transformations at each step
- Error paths where significant

### 3. Interactive Call Graph (`docs/architecture/call-graph.html`)

Analyze function/method calls across the codebase:
- Map which functions call which other functions
- Group functions by their module/file
- Identify entry points and heavily-called functions

Use the HTML viewer template from the skill directory. Generate a JSON graph structure and embed it in the template.

## Output

After generating all files, report:
- What was generated and where
- Key architectural insights discovered
- Any areas that were unclear or need human review

Open the call-graph.html path so the user can see it:
```
docs/architecture/call-graph.html
```
