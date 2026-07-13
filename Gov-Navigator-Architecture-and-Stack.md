# Government Service Navigator Chatbot — Architecture, Steps, and Stack

A conversational bot that tells people exactly which document, office, and requirements they need for common Philippine government transactions — grounded strictly in officially published Citizen's Charter data, never guessed from general knowledge.

---

## 1. Architecture (see diagram above)

**The one non-negotiable design principle:** the bot must never answer from an LLM's general training knowledge alone. Every previous piece of research in this project ran into government processes that changed, contradicted each other across sources, or were described inconsistently by outdated blog posts. An LLM guessing at government requirements would reproduce exactly that problem, at chatbot speed. So the architecture is built as **retrieval-first**: the bot can only say what's in the curated knowledge base, with a source and a "last verified" date attached to every answer — this is a RAG (retrieval-augmented generation) pattern, not a general-purpose chatbot.

**Components:**
- **User** — asks a question via Facebook Messenger (the dominant channel for this) or a simple web chat widget.
- **Query matcher** — takes the free-text question ("paano kumuha ng NBI clearance," "I need a barangay clearance for a job") and maps it to a specific service entry in the knowledge base. For the MVP's small catalog (~20–30 services), simple keyword/synonym matching is enough — no need for heavy ML here yet.
- **Knowledge base** — a structured PostgreSQL table per service: agency, service name, requirements list, fees, processing time, office/branch, source URL, and last-verified date.
- **Grounded answer** — the LLM's only job is to phrase the matched knowledge base entry into a natural response, and to say "I don't have verified info for that yet" when nothing matches — never to fill gaps from its own knowledge.
- **Feedback and review** — a "was this accurate?" flag on every answer, routed to an admin queue for manual verification before anything gets updated live. No auto-publishing of user-submitted corrections — that's how bad information gets in.
- **Citizen's Charters** — the official source, required by law (RA 11032) to exist for every government agency and LGU, manually curated into the knowledge base rather than scraped automatically at first (given the compliance inconsistency we found in that research).

---

## 2. Phased build plan

**Phase 0 — Data feasibility spike (before writing any bot code)**
- Check whether the Anti-Red Tape Authority (ARTA) maintains a consolidated portal of Citizen's Charters across agencies — if it exists, this could shortcut a huge amount of manual sourcing.
- Manually pull and structure Citizen's Charter data for the 8–10 highest-demand services: NBI clearance, DFA passport, barangay clearance, barangay certificate, PSA birth certificate, SSS registration, PhilHealth registration, Pag-IBIG registration. This becomes the seed knowledge base.
- Note each entry's source URL and today's date as "last verified" — this discipline matters from entry one.

**Phase 1 — MVP: simple web chat, seed catalog only**
- A basic web chat interface (doesn't need to be pretty yet) answering only the ~10 seeded services
- Keyword-based query matching — no LLM needed yet, just prove the retrieval-and-answer loop works end to end
- Every answer shows its source link and verification date, visibly, not buried

**Phase 2 — LLM-assisted understanding + Messenger deployment**
- Add an LLM layer (e.g., the Claude API) strictly constrained to phrase answers from retrieved knowledge base content — this is where natural, flexible question-asking ("paano," "what do I need for," slang, Taglish) starts working instead of requiring exact keyword matches
- Deploy via the Facebook Messenger Platform, since that's where the target users already are — no app install friction
- Add the feedback/flagging mechanism with an admin review queue (Django admin is enough for this)

**Phase 3 — Expand coverage**
- Add more national-agency services beyond the seed set
- Add the first pilot LGU-level data — start with one or two of the flood-prone Metro Manila cities identified earlier (e.g., Marikina), rather than attempting broad LGU coverage at once
- Build a lightweight "recheck reminder" — entries flagged for re-verification after a set number of months, so staleness doesn't silently accumulate

**Phase 4 — Scale and possible monetization angle**
- Broader agency/LGU coverage
- A genuinely interesting angle worth exploring at this stage: since RA 11032 *requires* agencies to publish and maintain this exact information, a well-built version of this tool could be pitched not just as a public consumer chatbot, but as a compliance-support tool agencies themselves might want — worth a conversation with ARTA or an individual agency once the consumer-facing version has real usage to point to.

---

## 3. Tech stack

| Layer | Choice | Why |
|---|---|---|
| Backend | Django + Django REST Framework | Reuses your existing skill set directly from ThesisLibrary |
| Database | PostgreSQL | Structured knowledge base with clear relational fields (service → requirements → source → date) |
| Chat channel | Facebook Messenger Platform API | Where Filipino users already are — avoids app-install friction entirely |
| Web fallback | Simple HTML/JS chat widget, or a lightweight React page | For anyone reaching it outside Messenger |
| LLM layer | Claude API (or similar), used strictly in a RAG pattern | Handles natural language flexibility; must be prompted to only answer from retrieved context, never from general knowledge |
| Query matching | Keyword/synonym matching for MVP; consider `pgvector` or lightweight embedding search once the catalog grows past ~50 services | Keeps early complexity low — you don't need a vector database for 10 services |
| Admin/content ops | Django admin | For curating knowledge base entries and reviewing flagged corrections |
| Hosting | Railway or Render | Simple multi-process deploys (web + any background jobs), avoids manual VPS management |
| Monitoring | Sentry | Catch broken query matches or LLM grounding failures early |

---

## 4. Skills needed

- Django + DRF (already have this)
- Facebook Messenger Platform integration (webhook handling, Send API) — new, but well-documented and not deeply technical
- Prompt design for retrieval-grounded LLM responses — the core new skill here; the goal is writing a system prompt and retrieval pipeline that makes it structurally hard for the model to answer outside the provided context
- Basic content curation/data entry discipline — this project lives or dies on the accuracy of the knowledge base, which is fundamentally an editorial/research skill as much as a coding one
- PostgreSQL schema design for the knowledge base

---

## 5. Ready-to-paste brief for a coding agent

```
I'm building a government service navigator chatbot for the Philippines. It
answers questions like "what do I need for an NBI clearance" or "how do I
get a barangay clearance" — but it must ONLY answer from a curated knowledge
base of officially sourced information, never from general training
knowledge, since Philippine government processes change often and
third-party blog sources are frequently outdated or contradictory.

Phase 0 — scaffold the knowledge base:
1. Create a Django app called `navigator` with a `GovService` model:
   agency (str), service_name (str), requirements (JSON list of strings),
   fees (str), processing_time (str), office_location (str),
   source_url (str), last_verified (date).
2. Seed it via Django admin or a fixture with 8-10 entries I'll provide
   manually, sourced from official Citizen's Charters (NBI clearance, DFA
   passport, barangay clearance, barangay certificate, PSA birth
   certificate, SSS registration, PhilHealth registration, Pag-IBIG
   registration).
3. Build a simple keyword-matching function: given a free-text query,
   return the best-matching GovService entry (or None if nothing matches
   well), using basic keyword/synonym overlap — no ML needed yet.
4. Build a minimal web chat view: a text input, a submit button, and a
   response area that renders the matched service's requirements, fees,
   processing time, source link, and last-verified date. If no match is
   found, show "I don't have verified info on that yet" rather than
   guessing.

Don't add the LLM layer, Messenger integration, or feedback/admin review
queue yet — just get the seeded keyword-match-and-display loop working
end to end first, so I can verify the core idea works before adding
natural language flexibility.
```

Feed back what actually works and doesn't from Phase 0 before moving to Phase 2's LLM layer — the keyword-matching limitations you hit will directly shape how tightly the retrieval prompt needs to be constrained once natural language enters the picture.
