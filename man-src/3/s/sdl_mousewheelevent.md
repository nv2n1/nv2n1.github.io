---
title: "SDL_MouseWheelEvent(3)"
name: "sdl_mousewheelevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mousewheelevent/"
description: "SDL_MouseWheelEvent – Mouse wheel event structure (event.wheel.*)"
---

<p>SDL_MouseWheelEvent – Mouse wheel event structure (event.wheel.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_MouseWheelEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_MOUSE_WHEEL */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID; /**&lt; The window with mouse focus, if any */
    SDL_MouseID which;  /**&lt; The mouse instance id in relative mode or 0 */
    float x;            /**&lt; The amount scrolled horizontally, positive to the right and negative to the left */
    float y;            /**&lt; The amount scrolled vertically, positive away from the user and negative toward the user */
    SDL_MouseWheelDirection direction; /**&lt; Set to one of the SDL_MOUSEWHEEL_* defines. When FLIPPED the values in X and Y will be opposite. Multiply by -1 to change them back */
    float mouse_x;      /**&lt; X coordinate, relative to window */
    float mouse_y;      /**&lt; Y coordinate, relative to window */
    Sint32 integer_x;   /**&lt; The amount scrolled horizontally, accumulated to whole scroll "ticks" (added in 3.2.12) */
    Sint32 integer_y;   /**&lt; The amount scrolled vertically, accumulated to whole scroll "ticks" (added in 3.2.12) */
} SDL_MouseWheelEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
