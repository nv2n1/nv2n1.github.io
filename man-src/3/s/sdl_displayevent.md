---
title: "SDL_DisplayEvent(3)"
name: "sdl_displayevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_displayevent/"
description: "SDL_DisplayEvent – Display state change event data (event.display.*)"
---

<p>SDL_DisplayEvent – Display state change event data (event.display.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_DisplayEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_DISPLAY_* */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_DisplayID displayID;/**&lt; The associated display */
    Sint32 data1;       /**&lt; event dependent data */
    Sint32 data2;       /**&lt; event dependent data */
} SDL_DisplayEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
