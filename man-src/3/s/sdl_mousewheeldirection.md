---
title: "SDL_MouseWheelDirection(3)"
name: "sdl_mousewheeldirection"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mousewheeldirection/"
description: "SDL_MouseWheelDirection – Scroll direction types for the Scroll event"
---

<p>SDL_MouseWheelDirection – Scroll direction types for the Scroll event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
typedef enum SDL_MouseWheelDirection
{
    SDL_MOUSEWHEEL_NORMAL,    /**&lt; The scroll direction is normal */
    SDL_MOUSEWHEEL_FLIPPED    /**&lt; The scroll direction is flipped / natural */
} SDL_MouseWheelDirection;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
