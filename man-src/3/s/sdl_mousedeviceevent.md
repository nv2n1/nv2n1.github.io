---
title: "SDL_MouseDeviceEvent(3)"
name: "sdl_mousedeviceevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mousedeviceevent/"
description: "SDL_MouseDeviceEvent – Mouse device event structure (event.mdevice.*)"
---

<p>SDL_MouseDeviceEvent – Mouse device event structure (event.mdevice.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_MouseDeviceEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_MOUSE_ADDED or SDL_EVENT_MOUSE_REMOVED */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_MouseID which;  /**&lt; The mouse instance id */
} SDL_MouseDeviceEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
