# Project Requirements

## Scope
- Markdown document ingestion and processing
- Knowledge base management for primary and secondary sources
- Prompt template storage
- LLM integration
- End-to-end content pipeline

## Acceptance Criteria
- Source files exist in `src/`
- Knowledge base folders exist with starter markdown files
- Prompt templates are centralized under `templates/`
- Configuration is available under `config/`

Project Requirements Document
AI Content Creator for HR Teams (ACPTO414)
Author/Lead: Prathibha
Date: May 22, 2026 | Version: 1.1
1. Project Overview & Value Proposition
The AI Content Creator is an AI-powered assistant designed to help Human Resources (HR)
and Talent Acquisition (TA) teams automate repetitive, high-volume content writing tasks. By
streamlining the creation of job descriptions, outreach emails, social media hiring posts, 
the tool enables HR teams to generate editable, high-quality, brand-aligned
drafts in seconds.
Core Goals
Efficiency: Significantly reduce the turnaround time required to draft standard recruit-
ment and branding assets.
Consistency: Maintain high standards of company tone, diversity/equity guidelines,
and core brand values.
Flexibility: Empower recruiters and managers by outputting fully editable drafts rather
than static, locked content.
2. Target User & Client Personas
Talent Acquisition Specialists: Need to quickly generate personalized outreach emails to
candidates to yield higher response and engagement rates.
Hiring Managers: Need to write precise, compelling, and compliant job descriptions with mini-
mal manual formatting effort.
Employer Branding Managers: Need to create engaging social media content (specifically
LinkedIn hiring posts) that represents the company’s culture and values.
3. Product Scope: MVP vs. Out-of-Scope
3.1 In-Scope (MVP)
The Minimum Viable Product centers around four core generation modules with dynamic tone/au-
dience tuning, an integrated editing workspace, and pre-packaged prompt templates:
1. Job Description Generator: Creates roles based on core parameters (title, level, key
responsibilities, location).
2. Recruitment Email Generator: Creates mail content for direct candidate outreach to invite the to apply.
3. LinkedIn Hiring Post Generator: Creates social media employer-branding posts.
4. Tone & Audience Controls: Toggles writing style (e.g., Professional, Warm, Casual, Inclu-
sive) and target groups.
5. Direct-Edit Workspace: A text area allowing users to live-edit, refine, and copy drafts
straight to their clipboard.
3.2 Out of Scope (Future Phases)
– Directly sending emails from the platform (e.g., Gmail/Outlook API integrations).
– Auto-evaluating candidates or resume screening.
– Candidate tracking or pipeline state management (ATS features).
– Multi-language generation support (relegated to Backlog for a future release).
Employer branding content generator
4.Functional Requirements & Acceptance Criteria
4.1 FR-01: Job Description Generation
Description: Users can input key structural parameters to generate structured job descriptions.
Inputs: Job Title, Department, Location (Remote/Hybrid/Onsite), Seniority Level, and Bulleted
Key Responsibilities.
✓ Missing optional parameters (e.g., department or seniority) must not break the prompt
generator; the AI should infer reasonable placeholders.
✓ Output must be structured clearly using Markdown/LaTeX-style headers for sections like
“Role Summary”, “Responsibilities”, and “Requirements”.
✓ Must automatically append a standardized company callout/boilerplate and an Equal
Opportunity Employer (EOE) statement at the bottom.
4.2 FR-02: Recruitment Email Generator
Description: Creates mail content for direct candidate outreach to contact one candidate or a small group, invite them to apply , explain why the role is a fit and follow up after sourcing
Inputs: Candidate Profile Snippet/Resume keywords, Target Role, Outreach Channel (Email,
LinkedIn InMail), and Tone.
✓ Output must contain clear , bracketed placeholders like [Candidate Name] or [Company
Name] for easy personalization.
✓ Output must always include a clear Call-To-Action (CTA) such as scheduling a quick intro
call.
4.3 FR-03: LinkedIn Hiring Post Generator
Description: Generate high-engagement social media posts signaling open roles or cultural
milestones.
Inputs: Job Title, Key Perk/Value Proposition (e.g., “four-day work week”, “unlimited learning
budget”), and Selected Tone.
✓ Output must stay within readable social limits and include relevant, highly searchable
hashtags (e.g., #Hiring, #TechJobs).
✓ Must use friendly, brand-safe emojis to break up text walling.
4.4 FR-04: Edit and copy output
Description: Provide users with the immediate ability to adjust the draft inside the app without
jumping to external document editors.
✓ Generated text must render inside a standard rich text editor or a fluid, editable textarea.
✓ A prominent “Copy to Clipboard” button must capture the text exactly as edited, utilizing
fallback clipboard actions to prevent iframe security blockages.
5 Technical Requirements & LLM Strategy
5.1 Prompt Construction & Orchestration
Prompt Builder Logic: Prompt templates must segregate system instructions from user-
provided inputs. System instructions should enforce constraints like “Do not hallucinate
facts”, “Ensure gender-neutral phrasing”, and “Maintain an executive yet welcoming tone.”
LLM Selection: The integration will leverage standard API calls (e.g., Gemini 2.5 Flash)
with structured parameters (lower temperature ∼0.4 to 0.6) to guarantee professional,
non-creative, and deterministic factual outputs.
Latency & UX: To counter LLM latency, the UI must show a real-time shimmer loader or an
active generation status instead of a locked screen.
6. Project Architecture & State Management
Frontend-First Architecture: The application should run inside a single-page reactive web
environment (e.g., React or simple responsive HTML5/JS).
In-Memory & Local State: To deliver an instant, lightweight user experience, user inputs,
temporary prompt variations, and generated drafts should live in the active state memory.
Storage Strategy: If database persistence is subsequently introduced for sharing templates
or history across team members, the application will integrate with secure, strict cloud-
database paths (e.g., Firestore scoped correctly under authenticated user spaces).
7 Product Backlog 
The development roadmap is divided into Kanban columns synchronized directly with the team’s
Trello board tracking system:
Table 1: Trello Board Status Mapping
Trello Column Task Name Reference / Notes
Backlog Employer Branding Content Generator FR-03 Core module
Candidate Nurture Message Generator FR-02 Core module
Multi-Language Support Future Scope
Todo Scope Review Finalize alignment on PRD
Codex Configuration Safety & System instructions
Project Setup Init repository & dependencies
App Skeleton Build general layout & navigation
Job Description Generator Implement FR-01 Form
Recruitment Email Generator Implement FR-02 Form
LinkedIn Hiring Post Generator Implement FR-03 Form
Tone and Audience Controls Add configuration selectors
Edit and Copy Output Rich text direct-edit area
Prompt Builder Logic Write modular generation code
LLM Generation Flow API integration & error retries
Validation and Testing Execute regression tests
Content Quality Review Check output safety & tone
In Progress Set up my Trello board Configure workflow columns
Project Requirements Draft, review, and lock down PRD
Review No items currently –
Done No items currently –
Traceability Matrix & Action Plan
1. Immediate Next Steps: Set up codex configuration
2. Upcoming Sprint Goals: Focus on picking up Project Setup and App Skeleton from the
Todo list to establish the foundational, local architecture of the HR Content Creator .
AI Coding-Agent Rules
Always check the project requirements before making code changes.
Do not expand scope without updating this document.
Record meaningful prompts that influenced the codebase.
Prefer small, reviewable changes over large speculative edits.
Ask before changing architecture, storage, or release scope.
Prompt Tracking Log

Change Log



