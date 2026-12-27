---
title: "SDL_PenAxisEvent(3)"
name: "sdl_penaxisevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_penaxisevent/"
description: "SDL_PenAxisEvent – Pressure-sensitive pen pressure / angle event structure (event.paxis.*)"
---

<p>SDL_PenAxisEvent – Pressure-sensitive pen pressure / angle event structure (event.paxis.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_PenAxisEvent
{
    SDL_EventType type;     /**&lt; SDL_EVENT_PEN_AXIS */
    Uint32 reserved;
    Uint64 timestamp;       /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID;  /**&lt; The window with pen focus, if any */
    SDL_PenID which;        /**&lt; The pen instance id */
    SDL_PenInputFlags pen_state;   /**&lt; Complete pen input state at time of event */
    float x;                /**&lt; X coordinate, relative to window */
    float y;                /**&lt; Y coordinate, relative to window */
    SDL_PenAxis axis;       /**&lt; Axis that has changed */
    float value;            /**&lt; New value of axis */
} SDL_PenAxisEvent;</code></pre><h2>DESCRIPTION</h2>
<p>You might get some of these events even if the pen isn't touching the tablet.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
