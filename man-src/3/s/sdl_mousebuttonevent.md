---
title: "sdl_mousebuttonevent(3)"
name: "sdl_mousebuttonevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mousebuttonevent/"
description: "SDL_MouseButtonEvent – Mouse button event structure (event.button.*)"
---

<p>SDL_MouseButtonEvent – Mouse button event structure (event.button.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_MouseButtonEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_MOUSE_BUTTON_DOWN or SDL_EVENT_MOUSE_BUTTON_UP */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID; /**&lt; The window with mouse focus, if any */
    SDL_MouseID which;  /**&lt; The mouse instance id in relative mode, SDL_TOUCH_MOUSEID for touch events, or 0 */
    Uint8 button;       /**&lt; The mouse button index */
    bool down;          /**&lt; true if the button is pressed */
    Uint8 clicks;       /**&lt; 1 for single-click, 2 for double-click, etc. */
    Uint8 padding;
    float x;            /**&lt; X coordinate, relative to window */
    float y;            /**&lt; Y coordinate, relative to window */
} SDL_MouseButtonEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
