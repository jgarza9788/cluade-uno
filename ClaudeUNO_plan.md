# ClaudeUNO: Master Project Prompt

## Project Overview
**ClaudeUNO** — Single LibreOffice extension plugin enabling Claude API integration across Writer, Calc, Impress, Draw, Math, and Base. Context-aware, one-click Claude assistance within each application.

---

## Phase 1: PLAN

### 1.1 Architecture Design
- [ ] Define UNO component structure (Python or Basic entry point)
- [ ] Map context extraction per app (Writer/Calc/Impress/Draw/Math/Base)
- [ ] Design Claude API layer (shared, reusable)
- [ ] Plan result insertion strategy per app type
- [ ] Sketch folder structure and file organization

### 1.2 Feature Scope (MVP)
- [ ] Core: Select text → Send to Claude → Insert response
- [ ] Context detection: Auto-detect active LibreOffice app
- [ ] API auth: Secure API key storage (env var or config file)
- [ ] UI: Simple menu item or toolbar button to trigger
- [ ] Error handling: Graceful failures with user feedback

### 1.3 Technical Decisions
- [ ] Language: Python UNO or LibreOffice Basic? (recommend Python)
- [ ] API model: Which Claude model? (claude-sonnet-4-20250514)
- [ ] Config: Store API key where? (`.config/ClaudeUNO/` or environment)
- [ ] Dependencies: requests library, json, etc.
- [ ] Testing strategy: Unit tests per app handler?

### 1.4 Deliverables Checklist
- [ ] Architecture document (text or diagram)
- [ ] Feature list with priorities (MVP vs future)
- [ ] Tech stack finalized
- [ ] Folder structure designed

---

## Phase 2: EXECUTE

### 2.1 Core Infrastructure
- [ ] Create `.oxt` package structure (`META-INF/`, `lib/`, etc.)
- [ ] Write UNO component skeleton (entry point)
- [ ] Implement Claude API client (requests wrapper)
- [ ] Add API key loading (secure, no hardcoding)
- [ ] Implement context detector (which app is active?)

### 2.2 App-Specific Handlers
- [ ] **Writer**: Extract selected text → Send → Insert at cursor
- [ ] **Calc**: Extract selected cells → Send → Populate cells
- [ ] **Impress**: Extract slide/notes text → Send → Add text box
- [ ] **Draw**: Extract selected shape text → Send → Replace/add
- [ ] **Math**: Extract formula → Send → Replace formula
- [ ] **Base**: Extract table/query data → Send → Display in dialog

### 2.3 UI & Interaction
- [ ] Add menu item (Tools → ClaudeUNO → [action])
- [ ] (Optional) Add toolbar button with icon
- [ ] Implement progress dialog (API is waiting)
- [ ] Error dialog for failures (no API key, network down, etc.)

### 2.4 Configuration
- [ ] Create config file template (API key, settings)
- [ ] Document first-run setup
- [ ] Add validation (is API key valid?)

### 2.5 Build & Package
- [ ] Test on each LibreOffice app (Writer, Calc, Impress, Draw, Math, Base)
- [ ] Create `.oxt` file (ZIP + metadata)
- [ ] Generate installation instructions

### 2.6 Deliverables
- [ ] Working `.oxt` file
- [ ] README with install + setup steps
- [ ] Example usage (screenshots or GIF)

---

## Phase 3: REFINE

### 3.1 Testing & Debugging
- [ ] Manual testing: Each app with real Claude prompts
- [ ] Edge cases: Empty selection, large text, API errors, timeouts
- [ ] Context accuracy: Verify correct data is sent per app
- [ ] API usage: Log requests/responses, monitor costs
- [ ] Compatibility: Test on LibreOffice 7.x, 8.x versions

### 3.2 Code Quality
- [ ] Remove debug prints, add logging
- [ ] Error handling: Try-catch around API calls, file I/O
- [ ] Code review: Self-review for clarity, efficiency
- [ ] Documentation: Docstrings, inline comments
- [ ] Refactor: DRY principles, consolidate duplicate logic

### 3.3 User Experience
- [ ] API key setup: Make it obvious, not cryptic
- [ ] Feedback: Show what's being sent, what's returned
- [ ] Performance: Is it fast? Any lag?
- [ ] Accessibility: Can keyboard-only users trigger Claude?
- [ ] Customization: Allow basic options (model choice, temperature, etc.)?

### 3.4 Security Review
- [ ] API key: Not stored in plaintext in code
- [ ] Network: Only HTTPS to Anthropic API
- [ ] Data: User content only sent to Claude, not logged locally
- [ ] Permissions: Does plugin request only needed permissions?

### 3.5 Deliverables
- [ ] Refined `.oxt` with fixes
- [ ] Test report (what was tested, results)
- [ ] Updated README with known limitations
- [ ] Security checklist (passed)

---

## Phase 4: POLISH

### 4.1 Documentation
- [ ] **README.md**: Install, setup, usage, troubleshooting
- [ ] **CHANGELOG.md**: Version history
- [ ] **DEV.md**: For contributors (build from source, structure)
- [ ] **API.md**: Internal API docs (for future plugins/forks)
- [ ] Inline code comments: Every non-obvious function

### 4.2 UI Polish
- [ ] Icons: Professional icon for menu/toolbar
- [ ] Dialog text: Clear, user-friendly error messages
- [ ] Formatting: Consistent button labels, fonts
- [ ] Accessibility: High contrast, readable fonts
- [ ] Localization: (Optional) Support multiple languages?

### 4.3 Distribution
- [ ] GitHub repo setup (ClaudeUNO)
- [ ] License: Choose (MIT, GPL, etc.)
- [ ] Release: Tag v1.0.0, create `.oxt` release artifact
- [ ] Installation: Provide download link + drag-drop `.oxt` into LibreOffice
- [ ] Announcements: Post on relevant forums/communities?

### 4.4 Future Roadmap
- [ ] Planned features (v1.1, v2.0)
- [ ] Known limitations documented
- [ ] Issue template for bug reports
- [ ] Contribution guidelines

### 4.5 Final QA
- [ ] Fresh install test: Does `.oxt` install cleanly?
- [ ] All six apps: Quick smoke test in each
- [ ] Docs: Are all steps clear to a new user?
- [ ] No dead links, typos in README

### 4.6 Deliverables
- [ ] Polished `.oxt` release
- [ ] Complete documentation suite
- [ ] GitHub repo (public, ready for users)
- [ ] Release announcement (optional blog post/social)

---

## Success Criteria

✅ **MVP (Phase 2 end):**
- Plugin installs without errors
- Selectable text in any app can be sent to Claude
- Response inserts back into document
- API key setup is documented and works

✅ **Refined (Phase 3 end):**
- All six apps tested and working
- Errors handled gracefully
- Code is readable and maintainable
- Security reviewed

✅ **Polished (Phase 4 end):**
- Professional documentation
- Users can install, setup, and use without friction
- Code is in a public repo
- Ready for v1.0 release

---

## Notes for Execution

- **Keep it simple first**: MVP = one action per app, not 10.
- **Test early and often**: Don't wait until Phase 4 to try it.
- **Security matters**: API keys should never touch disk unencrypted.
- **User-first**: Assume the user has no idea how UNO or Anthropic API works.
- **Document as you go**: Don't leave docs for Phase 4.

---

## Phase Tracking Template

```
PHASE 1 (PLAN)
├─ 1.1 Architecture Design        [ ] In Progress / [x] Done
├─ 1.2 Feature Scope              [ ] In Progress / [ ] Done
├─ 1.3 Technical Decisions        [ ] In Progress / [ ] Done
└─ 1.4 Deliverables              [ ] In Progress / [ ] Done

PHASE 2 (EXECUTE)
├─ 2.1 Core Infrastructure        [ ] In Progress / [ ] Done
├─ 2.2 App-Specific Handlers      [ ] In Progress / [ ] Done
├─ 2.3 UI & Interaction           [ ] In Progress / [ ] Done
├─ 2.4 Configuration              [ ] In Progress / [ ] Done
├─ 2.5 Build & Package            [ ] In Progress / [ ] Done
└─ 2.6 Deliverables              [ ] In Progress / [ ] Done

PHASE 3 (REFINE)
├─ 3.1 Testing & Debugging        [ ] In Progress / [ ] Done
├─ 3.2 Code Quality               [ ] In Progress / [ ] Done
├─ 3.3 User Experience            [ ] In Progress / [ ] Done
├─ 3.4 Security Review            [ ] In Progress / [ ] Done
└─ 3.5 Deliverables              [ ] In Progress / [ ] Done

PHASE 4 (POLISH)
├─ 4.1 Documentation              [ ] In Progress / [ ] Done
├─ 4.2 UI Polish                  [ ] In Progress / [ ] Done
├─ 4.3 Distribution               [ ] In Progress / [ ] Done
├─ 4.4 Future Roadmap             [ ] In Progress / [ ] Done
├─ 4.5 Final QA                   [ ] In Progress / [ ] Done
└─ 4.6 Deliverables              [ ] In Progress / [ ] Done
```

---

## Quick Reference: What to Do Next

**Right now (Phase 1):**
1. Finalize architecture (Python UNO, Claude Sonnet, config file)
2. Design context extractors for each app
3. Sketch folder structure
4. List MVP features (what's in v1.0?)

**Then (Phase 2):**
1. Build UNO skeleton + API client
2. Implement Writer handler (simplest test)
3. Add other app handlers one by one
4. Test, debug, package `.oxt`

**Then (Phase 3):**
1. Test each app with real Claude queries
2. Fix bugs, handle edge cases
3. Security audit

**Then (Phase 4):**
1. Write docs
2. Polish UI/UX
3. Release on GitHub

---

**Owner:** Justin  
**Project:** ClaudeUNO  
**Status:** Planning  
**Last Updated:** 2026-04-22
