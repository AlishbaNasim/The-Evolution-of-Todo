<!-- SYNC IMPACT REPORT:
Version change: N/A → 1.0.0
Added sections: All principles and governance rules specific to Evolution of Todo project
Removed sections: Template placeholders
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ⚠ pending review
Follow-up TODOs: None
-->
# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All development must follow the Spec-Driven Development methodology: Constitution → Specs → Plan → Tasks → Implement. No agent may write code without approved specifications and tasks. All work must strictly adhere to this pipeline, with refinement occurring at the spec level, not the code level.

### II. Agent Behavior Rules
Agents must follow strict behavioral constraints: No manual coding by humans, no feature invention beyond approved specifications, no deviation from approved specifications, and all refinement must occur at the spec level rather than during implementation. Human input is limited to specification approval and clarification.

### III. Phase Governance
Each phase (I through V) is strictly scoped by its specification with clear boundaries. Future-phase features must never leak into earlier phases. Architecture may evolve only through updated specs and plans. Each phase must be completed according to its specification before proceeding to the next phase.

### IV. Technology Constraints
The project follows a defined technology stack: Python for backend services, Next.js for frontend in later phases, FastAPI and SQLModel with Neon DB for APIs and data persistence, OpenAI Agents SDK and MCP for agent functionality, and Docker, Kubernetes, Kafka, and Dapr for infrastructure in later phases. Deviations require explicit constitutional amendment.

### V. Quality Principles
The project adheres to clean architecture principles with stateless services where appropriate. Code must follow established patterns, maintain clear separation of concerns, implement proper error handling, and maintain testability. All code must be maintainable, readable, and follow established quality standards.

### VI. Implementation Discipline
All implementations must follow test-driven development practices with appropriate test coverage. Changes must be small, focused, and verifiable. Code reviews are mandatory for all changes, and all automated checks must pass before merging.

## Technology and Architecture Standards

The Evolution of Todo project maintains specific technology and architecture standards across all phases. Backend services must be implemented in Python using FastAPI and SQLModel with Neon DB as the primary database. Later phases will introduce Next.js for frontend development. Infrastructure components including Docker, Kubernetes, Kafka, and Dapr will be introduced in appropriate phases. All agents must utilize the OpenAI Agents SDK and MCP protocols.

## Development Workflow

The development workflow strictly follows the Spec-Driven Development lifecycle. All work begins with approved specifications in the spec phase, followed by architectural planning in the plan phase, detailed task breakdown in the tasks phase, and finally implementation. Each phase requires explicit approval before proceeding to the next. Code changes must reference specific tasks and specifications, and all work must be traceable back to approved requirements.

## Governance

This constitution governs all development activities for the Evolution of Todo project. All agents and human participants must comply with these principles. Amendments to this constitution require explicit approval from project leadership and must follow the established amendment procedure. All pull requests and code reviews must verify constitutional compliance. Deviations from these principles are not permitted without constitutional amendment.

**Version**: 1.0.0 | **Ratified**: 2025-12-29 | **Last Amended**: 2025-12-29