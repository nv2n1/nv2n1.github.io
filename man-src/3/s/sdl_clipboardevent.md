---
title: "SDL_ClipboardEvent(3)"
name: "sdl_clipboardevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_clipboardevent/"
description: "SDL_ClipboardEvent – An event triggered when the clipboard contents have changed (event.clipboard.*)"
---

<p>SDL_ClipboardEvent – An event triggered when the clipboard contents have changed (event.clipboard.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_ClipboardEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_CLIPBOARD_UPDATE */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    bool owner;         /**&lt; are we owning the clipboard (internal update) */
    Sint32 num_mime_types;   /**&lt; number of mime types */
    const char **mime_types; /**&lt; current mime types */
} SDL_ClipboardEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
