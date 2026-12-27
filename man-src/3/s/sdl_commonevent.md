---
title: "SDL_CommonEvent(3)"
name: "sdl_commonevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_commonevent/"
description: "SDL_CommonEvent – Fields shared by every event"
---

<p>SDL_CommonEvent – Fields shared by every event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_CommonEvent
{
    Uint32 type;        /**&lt; Event type, shared with all events, Uint32 to cover user events which are not in the SDL_EventType enumeration */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
} SDL_CommonEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
