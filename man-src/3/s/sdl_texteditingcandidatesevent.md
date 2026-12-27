---
title: "SDL_TextEditingCandidatesEvent(3)"
name: "sdl_texteditingcandidatesevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_texteditingcandidatesevent/"
description: "SDL_TextEditingCandidatesEvent – Keyboard IME candidates event structure (event.edit_candidates.*)"
---

<p>SDL_TextEditingCandidatesEvent – Keyboard IME candidates event structure (event.edit_candidates.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_TextEditingCandidatesEvent
{
    SDL_EventType type;         /**&lt; SDL_EVENT_TEXT_EDITING_CANDIDATES */
    Uint32 reserved;
    Uint64 timestamp;           /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID;      /**&lt; The window with keyboard focus, if any */
    const char * const *candidates;    /**&lt; The list of candidates, or NULL if there are no candidates available */
    Sint32 num_candidates;      /**&lt; The number of strings in `candidates` */
    Sint32 selected_candidate;  /**&lt; The index of the selected candidate, or -1 if no candidate is selected */
    bool horizontal;          /**&lt; true if the list is horizontal, false if it's vertical */
    Uint8 padding1;
    Uint8 padding2;
    Uint8 padding3;
} SDL_TextEditingCandidatesEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
