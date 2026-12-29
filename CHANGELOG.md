# ClipFinder Changelog

## v1.5.0.2 — December 28, 2026

- **Auto reaction + game stills** pairs a face close-up with the action that prompted it. Choose square, TikTok or both in Story Edit or Downloader. Frame selection runs locally.
- **Review captions before export** is now separate from TikTok preview and off by default. You can still open **Fix captions** manually.
- Windows exports support color emoji in captions, handles and headlines. Short headlines can include a mood emoji.
- Story Edit and Post Studio use more specific quotes and reactions in drafts for TikTok, Instagram, YouTube Shorts and X.

## v1.5.0.1 — December 28, 2026

- Correct caption words and phrases locally with a match count, single-line or edit-wide replacement, direct editing and undo.
- Review captions before export in TikTok, square and unbranded videos. Both layouts share the corrections.
- Re-export corrected captions without another transcription. Preserve manual TikTok focus and still choices for unchanged edits.

## v1.5.0.0 — December 2026

### From a download to a finished edit

- Run Story Edit from Downloader or send selected Clip Finder results to the editor. Arrange continuations in playback order and remove matching overlap.
- Export Instagram square, TikTok vertical or both. Choose a streamer banner, add a personal logo and generate captions and platform-specific post drafts.
- Preview TikTok before export. Scrub through the cuts, click a person to adjust focus or right-click to frame a still in Regular IRL. Use Video/Game Chat or Gameplay Mode for live layouts.
- Turn off Clipping mode for unbranded landscape or vertical video. Music removal and censoring are optional for either workflow.

### Tools and setup

- Find Transcript inside Post Studio and thumbnail creation in Photo Studio.
- The first-run guide explains API keys and local Whisper. Optional OpenAI and Claude integrations use separately billed API accounts. Cloud editing can send transcripts and sampled frames to providers.
- Improved Kick VOD downloads and progress reporting. Windows setup includes the editor modules, and the update file also supports older single-file installations.

## v1.4.0.8 — December 2026

### 🐛 Bug Fixes
- **Kick clip downloads** failed with `HTTP 500, 500`: `kick.com/api/v2/clips/<id>[/play]` now answers "Server Error". `_kick_resolve_clip` uses `web.kick.com/api/v1/clips/<id>` first (`data.playback_url` HLS, channel, title, duration) with the v2 endpoints as fallback. Verified with a real clip through the Downloader queue (180 s, named "<channel> - <title>").
- **Kick channel clip list** (Browse channels) was empty: `kick.com/api/v2/channels/<slug>/clips?sort=date` returns no clips. `kick_list_clips` now resolves the channel id and pages `web.kick.com/api/v1/channels/<id>/clips` (20 per page, `cursor`), falling back to the v2 list.

## v1.4.0.7 — November 2026

### ✨ New
- **Section downloads** (Downloader → Download links → ✂ ONLY PART): Start / End / "No end? grab" boxes with a live preview. Per link: a range after the URL (`URL 8:03:00-8:10:00`) > the Start/End boxes > the link's own `?t=` (Kick `t=<s>`, YouTube `t=`/`start=`, Twitch `t=1h2m3s`, `#t=`); no end -> start + length (default 10:00, saved as `dl_section_len`). `_dl_run(url, folder, section)` passes `download_ranges` to yt-dlp, which fetches only the needed HLS segments (verified: 60 s of a 10.4 h Kick VOD in ~5 s; 30 s of a 4K YouTube video). File names get `[8h03m02s-8h04m02s]`. Clip Finder's link box and the channel browser are unchanged (whole video). Helpers `_parse_timecode`, `_url_start_time`, `_split_queue_line`, `_resolve_section` (27 unit cases incl. the Kick share link).

### 🐛 Bug Fixes
- Kick VOD downloads were renamed to `<hash> - master.m3u8 - ClipFinder.mp4` (the stream URL's metadata replaced the resolved channel/title at the final rename); the resolved names are now kept.

## v1.4.0.6 — November 2026

### 🐛 Bug Fixes
- **faster-whisper could not decode audio** (`av.open() got an unexpected keyword argument 'metadata_errors'`): installers since 1.4.0.3 bundled PyAV 19, which dropped that argument; faster-whisper 1.2.1 (latest) still passes it. `requirements.txt` pins `av>=11,<19`; PKG_REGISTRY gets an `av` entry with the same range so the start-up sync downgrades an installed 19.x (verified: 19.0.2 -> 18.1.0, stale dist-info removed); `_fw_av_compat` drops the argument meanwhile. `tools/smoke_pkgs.py` now decodes a WAV with `faster_whisper.audio.decode_audio` (verified: fails against PyAV 19).
- **pythonw has no stdout/stderr**: tqdm (openai-whisper model download) crashed with `'NoneType' object has no attribute 'write'`; both now point at `os.devnull` when missing (reproduced and verified under a console-less pythonw).
- `pm_constraints(exclude=...)`: a protected package being installed is no longer pinned to its own installed version (blocked the av downgrade: "requested av<19, constraint av==19.0.2").

### ✨ Changes
- **No automatic output folders**: removed the Downloads defaults (downloads, subtitles, thumbnails, upscaler, censor) and the "use the source video's folder" auto-fill in Clip Finder. Empty output boxes show a clickable "⚠ Pick a folder" tag (`_install_folder_tags`, all tabs incl. lazily built ones); every run path calls `_need_folder`, which opens a folder picker and aborts on cancel.

## v1.4.0.5 — November 2026

### 🐛 Bug Fixes
- **openai-whisper install** failed its import test (`No module named 'torch'`, and numba / tiktoken / more-itertools were never installed because it is staged `--no-deps`). The registry's `needs` was never read; `pm_stage` now adds missing `needs` entries (torch, from the CPU index) and the entry's new `deps` list to the shared transaction, and import-tests later groups against the batches staged earlier in the same call. Verified with the real embedded Python: deps + openai-whisper staged and import-tested OK; `whisper` transcribed a test clip.

## v1.4.0.4 — November 2026

### 🔧 Changes
- GitHub account renamed `thatspeedykid` → `marsscumbags`: `APP_REPO`, the vision_refs bootstrap URLs, the OpenRouter `HTTP-Referer`, the installer `WEBSITE` and README links now use `marsscumbags/clipfinder`. Verified 2026-11-09 that the old-name API / raw / release-asset URLs used by older builds redirect, and the new ones answer directly. The Kick edition files are unchanged.

## v1.4.0.3 — November 2026

### 🐛 Bug Fixes
- **Transcription repetition loops** ("that's it, that's it, ..."): whisper.cpp now runs with `-mc 0` (no previous-text context; reproduced the reported loop with ggml-base and the old flags). `--no-fallback` is kept: with temperature fallback on, real clips lost whole sentences and looped across segments. New `_clean_repeats` safety net on every `_do_transcribe` result (and the Censor path): a 1-8 word phrase repeated back to back 4+ times (single word 5+) is cut to 2 copies, the same line in 3+ consecutive segments is cut to 2, word timestamps trimmed with the text. openai-whisper fallback and the Censor faster-whisper call now use `condition_on_previous_text=False` + compression threshold.
- **Core Dependencies checked `opencv-python`** while the installer ships `opencv-contrib-python`, so OpenCV showed as missing; its Install button ran `pip install --target PKGS_DIR` inside the running app, died on a locked numpy `.pyd` and left numpy half-deleted. Status now accepts the registry `alt` names; inline Install buttons for registry packages go through `pm_stage` (staged, applied on restart).
- **Self-healing packages:** `pm_missing_files` compares each required package's RECORD with the disk; half-installed packages get state `broken` and are reinstalled by the start-up sync (verified: repaired a damaged numpy 2.5.3 on the first start). Update Center shows them with a 🔧 Repair button.
- **openai-whisper install** (`BackendUnavailable: Cannot import 'setuptools.build_meta'`): source-only packages (`sdist=True`) are built with `--no-build-isolation` after `pm_ensure_build_tools` puts setuptools + wheel into the embedded Python (its `._pth` ignores the PYTHONPATH pip's isolated build relies on).
- **faster-whisper model download** `[WinError 1314]` (symlink privilege): `HF_HUB_DISABLE_SYMLINKS=1` is set before anything imports huggingface_hub.

### ✨ Changes
- Editor tab switched off (`EDITOR_ENABLED = False`): hidden from the tab bar and the channel browser's Edit button; code kept.
- **How to use** tutorial (`TUTORIAL_STEPS`, `_show_tutorial`): 7 steps with action buttons (key pages, jump to Settings → API Keys scrolled to the top, Clip Finder, guide). Opens on first start or while no AI key is saved (until "Don't show at start" / Done sets `tutorial_done`); header button ❓ How to use. The old first-run package prompt never fired on installer builds (packages are bundled).
- Settings → **Help**: tutorial + What is what guide window (`GUIDE_SECTIONS`) for tabs, providers, engines, models and components.

## v1.4.0.2 — November 2026

### 🐛 Bug Fixes
- **Microsoft Defender quarantined `ClipFinder.exe` as "Settings Modifier" (PUA)** along with the Start Menu / Desktop shortcuts. The PyInstaller `--onefile` launcher EXE is removed: the shortcuts and the installer's "Launch now" start the embedded, PSF-signed `python\pythonw.exe clipfinder.py` directly (Start in = install folder). The installer deletes the old `clipfinder.exe` and its shortcuts on upgrade. `build_launcher.py` and the PyInstaller build step are gone; CI now fails if a `clipfinder.exe` ships or if `pythonw.exe` is missing or not validly signed.

### 🔌 Providers / downloads (re-verified 2026-11-07)
- **OpenRouter:** dead `:free` ids removed (`deepseek-v4-flash-0731`, `nemotron-3-super-120b-a12b`, `nex-n2.5-pro`, `nex-n2.5-mini`, `qwen3.8-27b`); now `nemotron-3-ultra-550b-a55b`, `nemotron-3.5-super-vl`, `gemma-4-31b-it`, `gemma-4-26b-a4b-it`, `nemotron-3.5-lightning`, `openrouter/free`. All Nemotron 3.x get low reasoning effort + token headroom.
- **Gemini:** `gemini-2.5-flash` (deprecated, routed to 3.5-flash-lite from 2026-12-01) replaced by `gemini-3.6-flash`.
- **curl-cffi** registry range `>=0.10,<0.18` (yt-dlp 2026.10.26 accepts `<0.18` and pins 0.17.0).
- **Node.js** portable download `v24.21.0` → `v24.22.2` (24.22.1 = security release).
- Unchanged and verified: Groq (`gpt-oss-120b/20b`, `qwen3.8-27b`), Kick v1/v2 + web.kick.com endpoints, Twitch GQL.

## v1.4.0.1 — September 2026

### 🐛 Bug Fixes
- **Music Removal engine install failed with `No module named 'demucs'`** on installer builds: the embedded Python has a `python312._pth` file, which makes Python ignore `PYTHONPATH`. The engine smoke test and runner now put the engine folder on `sys.path` from inside the interpreter (`_um_module_cmd`). Verified with the real embedded Python (real engine install + real separation run). Same fix for the gallery-dl Instagram fallback.

## v1.4.0.0 — September 2026 (the revamp)

### 🔄 Update system (rewritten)
- Package registry with per-package policy (latest / compatible range / keep), groups that must move together (pydantic + pydantic-core, numba + llvmlite, …), protected packages, conflict detection and one-click Repair
- Updates are **staged, import-tested in isolation and swapped in at the next start** (RECORD-driven file moves, rollback on failure); single-instance lock so a running copy is never updated underneath itself
- App self-update: validated `clipfinder.py`, timestamped backup, one-click rollback, auto-rollback guard if the new version fails to start; background update check
- Isolated **Demucs engine** (own venv with its own PyTorch) instead of importing torch/demucs into the app process
- Settings → **Update Center** replaces "Update All Packages"; yt-dlp is no longer hard-pinned; `curl-cffi` range 0.10–0.16; startup installs only what is missing

### ⬇️ Downloader
- **Kick VOD/clip downloads fixed** for the new UUIDv7 ids and `web.kick.com` API (Chrome-impersonated requests, public HLS master)
- **YouTube:** JS runtime for yt-dlp (Node ≥ 22, portable Node 24 downloaded on demand; ignores the EOL Node 20 older builds installed); removed ios/web client hacks and the bgutil plugin
- Audio-only downloads no longer forced through `-c:a aac` (mp3 was broken); rename keeps the real extension; cancel stops the retry loop; `_cftmp_*` partials cleaned; queue summary counts real successes; host-based site detection; browser cookies actually passed to yt-dlp; `outdir` NameError in the Instagram fallback
- Twitch: anonymous first (stale cookies caused HTTP 401), friendly "video does not exist"
- **Auto-transcribe** checkbox (exclusive with auto-load)
- **Channel browser** (Downloader → Browse channels): Kick VODs/Clips, Twitch VODs/Clips, YouTube Streams/Videos/Shorts with thumbnails; Kick tab removed from Clip Finder

### 🚀 Post Studio (rewritten)
- Master caption prompt (TikTok / Instagram / YouTube Shorts / X), strict output contract + tolerant parser, hard-rule enforcement and rules-check panel, editable Event & creator rules block (SeeEx is the default content; clearing it retires the event everywhere) with event mode, creator tag reminders, iteration buttons, version history, per-person handle memory; provider order Gemini → OpenRouter → Groq
- Removed the old 3-option tweet generator (orphaned code that raised NameError)

### 🤖 AI
- Groq: `llama-3.3-70b` / `llama-3.1-8b` (shut down 2026-08-16) → `gpt-oss-120b/20b`, `qwen3.8-27b`; Gemini 3.5-flash-lite / 3.8-flash with per-family thinking config; OpenRouter free list rebuilt (`openrouter/free` router)
- google-genai 2.x, groq 1.x, openai 3.x call shapes (`_gemini_complete`, `_groq_complete`, `_openrouter_complete`), None-safe responses, retired-model and rate-limit fallthrough
- Groq free-tier prompt budgeting (8K tokens/min): smaller chunks, transcript trimmed instead of the instructions

### 🎨 Theme v2
- Per-monitor DPI awareness + scaled pixel constants, Windows 11 dark title bar/caption colors, WCAG-AA palette, active-tab underline, hover/focus polish, accent presets (Settings → Appearance, restart to apply)

### 🎬 Features & fixes
- 9:16 face tracking via OpenCV YuNet (OpenCV 5 removed Haar cascades, mediapipe's legacy API is gone); no runtime pip install
- Music Removal on the isolated engine: progress, cancel, summary, engine status
- ~150 audited defects fixed across transcription, Auto Edit, Censor, Clip Finder, export/queue/subtitles, Editor, Studio, Thumbnails, Settings (see git log for the per-area commits): invalid whisper.cpp flag (`-vth`) that forced CPU fallback, stale cancel flags, atomic config writes with `.bak`, PBKDF2 key export, heatmap crash, placeholder text sent to the AI, censor word matching ("Scunthorpe"), download-complete popup NameError, and more
- Launch: ~10 s hang removed (no eager ML imports, no unpinned installs on the UI path)

### 📦 Build & release
- `tools/release_version.py` is the single source of truth for the version; CI fails on any mismatch and verifies the version inside the built installer
- Slimmer installer (heavy optional packages install on demand); uninstaller removes package caches
- Node/Python pins updated (embedded Python 3.12.x)

## v1.3.9.0 — July 2026

### 🤖 AI Providers — Refreshed & Verified
- Removed decommissioned Groq models: `llama-3.1-70b-versatile` (dead since Jan 2025) and `llama3-8b-8192` (dead since Aug 2025) — these were returning 400 errors
- Added `openai/gpt-oss-120b` and `openai/gpt-oss-20b` as future-proof successors (`llama-3.x` versatile/instant deprecate Aug 16 2026)
- OpenRouter: removed dead/nonexistent IDs (`qwen3.6-plus`, `gemma-3-12b-it`, `mistral-small-3.1`); added verified `qwen3-next-80b`, `gemma-4-31b`, `nemotron-nano-9b`
- Every model ID verified against the live Groq + OpenRouter catalogs
- Synced `clipfinder_core.py` model list to match (it was even further out of date)

### ✂️ Better Clips — Selection Overhaul
- Clip cuts now **snap to real sentence boundaries** — no more mid-word or mid-thought starts/ends
- The 60–160s length rule is now **enforced in code**, not just requested in the prompt: too-short clips are extended toward the ideal length, over-long clips are trimmed, and clips that can't form a real moment are dropped
- **Overlapping near-duplicate clips** (from different providers/chunks) are merged, keeping the higher-scored one
- Clips are ranked by score, then by the hook/engagement/value/shareability sub-scores
- Fixed a broken "verify descriptions" pass that silently did nothing and could overwrite the AI's summary with a raw transcript fragment

### 🐛 Bug Fixes
- **Auto-updater:** fixed a crash (`UnboundLocalError` on `tag`) that broke updates for anyone updating to a release with `clipfinder.py` attached as an asset
- **Auto-updater:** fixed a crash (`NameError` on `shutil`) when `clipfinder.py` isn't in the default folder
- **Transcription:** fixed whisper "Go. Go. Go." hallucination loops — added logprob threshold + no-fallback (whisper.cpp) and `no_speech` / `compression_ratio` / `condition_on_previous_text` (faster-whisper)
- **AI provider UI:** fixed the provider note and "Get free key" URL never displaying (an infinite recursion swallowed by a bare `except`)
- **AI analysis:** an empty transcript section is no longer logged as an error with 3 wasted retries — it's recognized as "no clip here" after one cross-check

### ⚡ Performance
- Fixed the **~5-second freeze on every launch** — startup no longer imports the entire ML stack (torch, OpenCV, whisper) just to check packages exist; it uses `importlib.find_spec` instead

### 🎨 UI
- Fixed unreadable secondary text — the muted label color was darker than the tertiary one (inverted contrast); it's now properly legible on the dark background

> **Note:** the auto-updater fixes only take effect from v1.3.9.0 onward. If your current version's auto-update fails, download this release manually once — future updates will work automatically.

## v1.3.6 — May 2026

### 🎯 Vision Mode (NEW)
- Added **🎯 Vision Mode** button next to Normal/Interview
- Samples video frames every 30 seconds and sends to Gemini Vision API for visual analysis
- Can detect clothing ("girl in white shirt"), scenes ("outdoor"), content type ("gambling"), emotions ("funny reaction moments") — anything visual that transcript can't see
- Instructions box placeholder updates automatically based on selected mode:
  - Normal: `ignore last hour · skip gambling · focus on drama · only clips of [name] (transcript-based only)`
  - Vision: `girl in white shirt · gambling scenes · outdoor moments · funny reactions (visual AI — sees the video)`
- Automatically rotates through all Gemini keys AND all models (2.5-flash → 2.5-flash-lite → 2.0-flash) on 503/429 errors
- Falls back gracefully to normal transcript analysis if Vision Mode fails
- Warning popup on first click explains tradeoffs (2-5x slower, uses Gemini quota)

### ⚡ GPU Transcription — NVIDIA (Complete Rework)
- Completely reworked NVIDIA GPU support — replaced faster-whisper/ctranslate2 entirely
- Now uses **whisper.cpp cuBLAS binary** — same proven approach as AMD Vulkan, just NVIDIA build
- No CUDA toolkit required — only needs NVIDIA GPU driver
- Settings → **Install NVIDIA CUDA Support** downloads ~150MB cuBLAS binary automatically
- Eliminates ctranslate2/cuDNN version compatibility issues permanently
- Supports GTX 900 series and newer (CUDA Compute Capability 5.0+)
- Transcript tab also uses GPU transcription (same code path as Clip Finder tab)

### ⚡ GPU Transcription — AMD Vulkan (Fixes)
- Fixed whisper.cpp binary download — now correctly downloads Vulkan build with ggml-vulkan.dll
- Added ggml-vulkan.dll verification after extraction — auto-retries with correct binary if missing
- Fixed unsupported flags (-ngl, --gpu-device) that caused whisper.cpp to exit silently
- Fixed cancelled flag so reader threads stop immediately on cancel/close
- Whisper process now killed properly when app closes
- RX 6600 XT confirmed working at 73% GPU, ~10min for 106min video with medium model
- Emulated progress bar for whisper.cpp (estimates based on ~0.35x realtime for GPU)
- Whisper.cpp stderr now shown in ClipFinder log window for debugging

### 🤖 AI Provider Improvements
- **Gemini**: Removed dead gemini-1.5-flash-latest model (404 — permanently shut down)
- **Gemini**: Updated model list to gemini-2.5-flash → gemini-2.5-flash-lite → gemini-2.0-flash
- **Gemini**: 404 errors now caught and fall through to next model
- **Gemini**: max_output_tokens raised from 4096 → 8192 across all calls
- **Gemini**: Added JSON-only instruction prefix to every call to reduce markdown fence wrapping
- **Groq**: Reordered models — llama-3.3-70b-versatile first (32k context) instead of 8b
- **Groq**: Model rotation on 429 — tries next model instead of hammering same model
- **All providers**: Removed 30/60/90s waits — immediately tries next provider on failure

### 📝 JSON Parser Improvements
- Added intelligent truncated JSON repair — tracks bracket depth to extract all complete objects
- Even when Gemini hits token limit mid-response, recovers all clips written before cutoff
- Parser now handles responses starting with [ directly (no fences) correctly
- Strips ALL markdown fence variants (```json, ```JSON, bare ```)

### 📝 Instructions Box (formerly Context)
- Renamed "Context:" → "Instructions:" in Clip Finder tab
- Mode-aware placeholder text that changes when switching modes
- Instructions sent at TOP and BOTTOM of AI prompt as MANDATORY EDITOR INSTRUCTIONS
- Time-range filtering, topic filtering, and person filtering all work via transcript text
- Visual instructions work in Vision Mode only

### 🐦 Tweet Generator Improvements
- Tabs renamed: Option 1/2/3 → Hot Take / Quote / Announcement
- All 3 tabs now use the same selected tone with different angles
- Added Exaggerate mode — multi-line storytelling format with escalating drama
- Fixed KeyError crash that silently broke the Transcript tab
- Removed hardcoded streamer names from hashtag rules (was hallucinating Mizkif/KSI/xQc)
- Hashtags now only use names actually mentioned in the transcript

### 📥 Downloader Improvements
- **Instagram**: Added gallery-dl fallback when yt-dlp fails (Stories/private content)
- **Instagram**: Skips web client — goes straight to best[ext=mp4] with cookies
- **Instagram**: Friendly error messages for login required and locked browser cookie DB
- **Browser cookies**: Supported browsers: Chrome, Firefox, Edge, Brave, Opera, Safari
- **File renaming**: Fixed bug where ANY file containing "NA" in folder got renamed
- File renaming now only touches the specific downloaded file

### 🎬 Clip Finding Improvements
- Added UNIQUENESS rule: every clip must be a different moment with a different title
- Clips spread across full transcript — different timestamps, topics, people

### 🛠 Bug Fixes
- Fixed Transcript tab not loading (KeyError in _refresh_tweet_tones)
- Fixed _ensure_tab_built NameError on Settings tab click
- Fixed download auto-load path not sticking after tab switch
- Fixed Demucs launcher UTF-8 encoding error
- Fixed duplicate except clause in rename logic
- Fixed Vision Mode not finding Gemini keys
- Added os.add_dll_directory() for proper Windows DLL search path
- Log window right-click menu: Copy Selection / Copy All / Clear Log

---

## Contributors
- [RageTear](https://x.com/Ragetear_Thex) — NVIDIA GPU testing and troubleshooting for v1.3.6

---

## v1.3.5.x — April 2026
- Initial whisper.cpp Vulkan GPU support for AMD/Intel
- NVIDIA CUDA via faster-whisper (replaced in v1.3.6)
- Multi-key Gemini support with key rotation
- Parallel AI dispatch across providers
- Interview mode, censor tab, subtitle burning
- Auto-updater via GitHub releases

---

## v1.3.6.1 — May 2026

### 🏗 Cross-Platform Architecture
- Extracted `clipfinder_core.py` — shared AI logic, prompts, transcription, and analysis
- Windows behavior unchanged — core is imported transparently
- Lays groundwork for upcoming Mac and Linux releases
- App launches slightly faster — Python caches core module as `.pyc` separately
- Auto-updater now downloads `clipfinder_core.py` alongside `clipfinder.py`
- Graceful fallback if `clipfinder_core.py` missing — old shortcuts never break
- NSIS installer updated to bundle `clipfinder_core.py`

### 🐛 Bug Fixes
- **Decommissioned models**: Auto-detected and permanently removed when API returns 400 decommissioned — never retried across sessions. Applies to Groq, Gemini, OpenRouter
- **mixtral-8x7b-32768**: Pre-removed from Groq model list (decommissioned by Groq)
- **OpenCV numpy spam**: Fixed by adding pkgs to sys.path at line 3, before any imports
- **_ensure_tab_built NameError**: Fixed — now correctly uses self._ensure_tab_built with hasattr guard
- **Dead models persistence**: Saved to clipfinder_config.json, loaded on every startup

---

## v1.3.7 — May 2026

### 🚀 Auto-Bootstrap System (Cross-Version Update Fix)
- App now checks for `clipfinder_core.py` on EVERY launch before the window opens
- If missing or outdated: shows a mini splash screen, downloads core from GitHub, restarts automatically
- Users on any older version get core + vision_refs delivered automatically on next launch
- No manual action needed — seamless upgrade for everyone
- Also checks if `clipfinder.py` is newer than `clipfinder_core.py` — forces re-download if outdated
- Default vision reference images (Stake, Roobet, Rainbet) auto-downloaded to `vision_refs/` in background

### 🎯 Vision Mode — Pre-Filter Transcript (Major Improvement)
- Vision Mode now strips excluded content FROM the transcript before sending to AI
- Gambling sections identified visually → those transcript lines removed entirely
- AI never sees the excluded content → cleaner clips, faster processing, fewer tokens
- Consecutive excluded timestamps merged into continuous blocks (±3min gap = same block)
- 60s padding added before/after each excluded block for safety
- Log now shows: `🎯 Excluding 2 gambling block(s): 34:00-37:00, 44:30-50:00`
- Progress bar shows: `⏳ Vision filtered transcript — AI finding clips... (may look frozen, let it run)`

### ⚡ Smart Transcribe (NEW)
- New checkbox next to mode buttons: `⚡ Smart Transcribe`
- Off by default — opt in consciously
- When enabled: parses instructions for time cutoffs, passes `-d` flag to whisper.cpp
- Whisper.cpp physically stops transcribing at the cutoff — genuinely faster
- Example: "ignore last hour" on a 109min video → whisper stops at 49min (~2x faster)
- Hover over checkbox for tooltip explaining what it does

### 📋 Instruction-Based Transcript Filtering
- All modes now parse instructions for time-based filters before sending to AI
- Supported phrases:
  - `ignore last hour` / `ignore the last hour` / `skip last hour`
  - `ignore last 30 minutes` / `skip last 2 hours`
  - `ignore first 30 minutes` / `skip first hour`
- Log shows: `📋 Instruction filter: skipping last 1 hour → transcript ends at 1:09:00`
- Works in Normal, Interview, and Vision modes
- Fixed: filter now correctly updates `full_text` sent to AI (was using stale variable)

### 🎯 Vision Mode Reference Images
- New section in Settings: `🎯 Vision Mode — Reference Images` (above Update Modules)
- `📁 Open Reference Images Folder` button — drop screenshots to teach Vision what to find/avoid
- `🔍 Scan & Label New Images` — Gemini Vision auto-identifies and renames images
- Default references bundled: Stake, Roobet, Rainbet casino logos
- NSIS installer now bundles `vision_refs/` folder with default images

### 🤖 AI Provider Improvements
- Removed `gemini-2.0-flash` — deprecated, shuts down June 1 2026
- Model list now: `gemini-2.5-flash → gemini-2.5-flash-lite`
- Vision Mode progressive fallback: 30 frames → 15 frames → 10 frames on failure
- Fixed JSON fence stripping for Vision Mode responses (MULTILINE regex)
- Fixed frame count: hard cap of 60 applied before extraction, reduced to 30 with reference images

### 🛠 Bug Fixes
- Fixed `full_text = transcript` using unfiltered transcript (instruction filter had no effect)
- Fixed regex not matching `"ignore the last hour"` (no number pattern added)
- Fixed `_ref_images` used before assignment (scope error in Vision Mode)
- Fixed provider status flickering — debounced to 300ms, auto-refresh changed to 5 minutes
- Added manual `↺ Refresh Status` button in AI Provider Status section
- Startup lag reduced — prebuild deferred to 4s, provider refresh to 1.5s/2s
