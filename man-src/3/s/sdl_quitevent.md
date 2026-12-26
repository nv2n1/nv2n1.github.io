---
title: "sdl_quitevent(3)"
name: "sdl_quitevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_quitevent/"
description: "SDL_QuitEvent – The \"quit requested\" event"
---

<p>SDL_QuitEvent – The &quot;quit requested&quot; event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_QuitEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_QUIT */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
} SDL_QuitEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
