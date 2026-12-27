---
title: "SDL_PenButtonEvent(3)"
name: "sdl_penbuttonevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_penbuttonevent/"
description: "SDL_PenButtonEvent – Pressure-sensitive pen button event structure (event.pbutton.*)"
---

<p>SDL_PenButtonEvent – Pressure-sensitive pen button event structure (event.pbutton.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_PenButtonEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_PEN_BUTTON_DOWN or SDL_EVENT_PEN_BUTTON_UP */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID; /**&lt; The window with mouse focus, if any */
    SDL_PenID which;        /**&lt; The pen instance id */
    SDL_PenInputFlags pen_state;   /**&lt; Complete pen input state at time of event */
    float x;                /**&lt; X coordinate, relative to window */
    float y;                /**&lt; Y coordinate, relative to window */
    Uint8 button;       /**&lt; The pen button index (first button is 1). */
    bool down;      /**&lt; true if the button is pressed */
} SDL_PenButtonEvent;</code></pre><h2>DESCRIPTION</h2>
<p>This is for buttons on the pen itself that the user might click. The pen itself pressing down to draw triggers a <b>SDL_EVENT_PEN_DOWN</b> event instead.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
