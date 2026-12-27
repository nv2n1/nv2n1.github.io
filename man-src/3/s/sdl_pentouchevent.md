---
title: "SDL_PenTouchEvent(3)"
name: "sdl_pentouchevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pentouchevent/"
description: "SDL_PenTouchEvent – Pressure-sensitive pen touched event structure (event.ptouch.*)"
---

<p>SDL_PenTouchEvent – Pressure-sensitive pen touched event structure (event.ptouch.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_PenTouchEvent
{
    SDL_EventType type;     /**&lt; SDL_EVENT_PEN_DOWN or SDL_EVENT_PEN_UP */
    Uint32 reserved;
    Uint64 timestamp;       /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID;  /**&lt; The window with pen focus, if any */
    SDL_PenID which;        /**&lt; The pen instance id */
    SDL_PenInputFlags pen_state;   /**&lt; Complete pen input state at time of event */
    float x;                /**&lt; X coordinate, relative to window */
    float y;                /**&lt; Y coordinate, relative to window */
    bool eraser;        /**&lt; true if eraser end is used (not all pens support this). */
    bool down;          /**&lt; true if the pen is touching or false if the pen is lifted off */
} SDL_PenTouchEvent;</code></pre><h2>DESCRIPTION</h2>
<p>These events come when a pen touches a surface (a tablet, etc), or lifts off from one.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
