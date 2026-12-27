---
title: "SDL_PenMotionEvent(3)"
name: "sdl_penmotionevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_penmotionevent/"
description: "SDL_PenMotionEvent – Pressure-sensitive pen motion event structure (event.pmotion.*)"
---

<p>SDL_PenMotionEvent – Pressure-sensitive pen motion event structure (event.pmotion.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_PenMotionEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_PEN_MOTION */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID; /**&lt; The window with pen focus, if any */
    SDL_PenID which;        /**&lt; The pen instance id */
    SDL_PenInputFlags pen_state;   /**&lt; Complete pen input state at time of event */
    float x;                /**&lt; X coordinate, relative to window */
    float y;                /**&lt; Y coordinate, relative to window */
} SDL_PenMotionEvent;</code></pre><h2>DESCRIPTION</h2>
<p>Depending on the hardware, you may get motion events when the pen is not touching a tablet, for tracking a pen even when it isn't drawing. You should listen for <b>SDL_EVENT_PEN_DOWN</b> and <b>SDL_EVENT_PEN_UP</b> events, or check <b>pen_state &amp; SDL_PEN_INPUT_DOWN</b> to decide if a pen is &quot;drawing&quot; when dealing with pen motion.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
