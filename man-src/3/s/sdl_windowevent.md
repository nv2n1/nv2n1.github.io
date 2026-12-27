---
title: "SDL_WindowEvent(3)"
name: "sdl_windowevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_windowevent/"
description: "SDL_WindowEvent – Window state change event data (event.window.*)"
---

<p>SDL_WindowEvent – Window state change event data (event.window.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_WindowEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_WINDOW_* */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID; /**&lt; The associated window */
    Sint32 data1;       /**&lt; event dependent data */
    Sint32 data2;       /**&lt; event dependent data */
} SDL_WindowEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
