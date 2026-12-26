---
title: "sdl_mousemotionevent(3)"
name: "sdl_mousemotionevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mousemotionevent/"
description: "SDL_MouseMotionEvent – Mouse motion event structure (event.motion.*)"
---

<p>SDL_MouseMotionEvent – Mouse motion event structure (event.motion.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_MouseMotionEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_MOUSE_MOTION */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID; /**&lt; The window with mouse focus, if any */
    SDL_MouseID which;  /**&lt; The mouse instance id in relative mode, SDL_TOUCH_MOUSEID for touch events, SDL_PEN_MOUSEID for pen events, or 0 */
    SDL_MouseButtonFlags state;       /**&lt; The current button state */
    float x;            /**&lt; X coordinate, relative to window */
    float y;            /**&lt; Y coordinate, relative to window */
    float xrel;         /**&lt; The relative motion in the X direction */
    float yrel;         /**&lt; The relative motion in the Y direction */
} SDL_MouseMotionEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
