---
title: "SDL_TextEditingEvent(3)"
name: "sdl_texteditingevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_texteditingevent/"
description: "SDL_TextEditingEvent – Keyboard text editing event structure (event.edit.*)"
---

<p>SDL_TextEditingEvent – Keyboard text editing event structure (event.edit.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_TextEditingEvent
{
    SDL_EventType type;         /**&lt; SDL_EVENT_TEXT_EDITING */
    Uint32 reserved;
    Uint64 timestamp;           /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID;      /**&lt; The window with keyboard focus, if any */
    const char *text;           /**&lt; The editing text */
    Sint32 start;               /**&lt; The start cursor of selected editing text, or -1 if not set */
    Sint32 length;              /**&lt; The length of selected editing text, or -1 if not set */
} SDL_TextEditingEvent;</code></pre><h2>DESCRIPTION</h2>
<p>The start cursor is the position, in UTF-8 characters, where new typing will be inserted into the editing text. The length is the number of UTF-8 characters that will be replaced by new typing.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
