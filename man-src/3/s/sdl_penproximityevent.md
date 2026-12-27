---
title: "SDL_PenProximityEvent(3)"
name: "sdl_penproximityevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_penproximityevent/"
description: "SDL_PenProximityEvent – Pressure-sensitive pen proximity event structure (event.pproximity.*)"
---

<p>SDL_PenProximityEvent – Pressure-sensitive pen proximity event structure (event.pproximity.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_PenProximityEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_PEN_PROXIMITY_IN or SDL_EVENT_PEN_PROXIMITY_OUT */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID; /**&lt; The window with pen focus, if any */
    SDL_PenID which;        /**&lt; The pen instance id */
} SDL_PenProximityEvent;</code></pre><h2>DESCRIPTION</h2>
<p>When a pen becomes visible to the system (it is close enough to a tablet, etc), SDL will send an <b>SDL_EVENT_PEN_PROXIMITY_IN</b> event with the new pen's ID. This ID is valid until the pen leaves proximity again (has been removed from the tablet's area, the tablet has been unplugged, etc). If the same pen reenters proximity again, it will be given a new ID.</p>
<p>Note that &quot;proximity&quot; means &quot;close enough for the tablet to know the tool is there.&quot; The pen touching and lifting off from the tablet while not leaving the area are handled by <b>SDL_EVENT_PEN_DOWN</b> and <b>SDL_EVENT_PEN_UP</b>.</p>
<p>Not all platforms have a window associated with the pen during proximity events. Some wait until motion/button/etc events to offer this info.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
