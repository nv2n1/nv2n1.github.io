---
title: "SDL_CursorFrameInfo(3)"
name: "sdl_cursorframeinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_cursorframeinfo/"
description: "SDL_CursorFrameInfo – Animated cursor frame info."
---

<p>SDL_CursorFrameInfo – Animated cursor frame info.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
typedef struct SDL_CursorFrameInfo
{
    SDL_Surface *surface; /**&lt; The surface data for this frame */
    Uint32 duration;      /**&lt; The frame duration in milliseconds (a duration of 0 is infinite) */
} SDL_CursorFrameInfo;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.4.0.</p>
